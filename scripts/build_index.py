#!/usr/bin/env python3
"""Rebuild and validate the layered indexes of ai-atlas.

  python3 scripts/build_index.py           validate cards, rewrite every INDEX.md / index.json
  python3 scripts/build_index.py --check   validate and fail if any index is stale (CI, pre-commit)

Standard library only, no network. Indexes are generated: never edit INDEX.md or index.json by hand.
Limits and fields are documented in SCHEMA.md; keep both in sync (bump SCHEMA_VERSION when fields change).
"""
import json, os, re, subprocess, sys
from datetime import date, timedelta
from collections import Counter, defaultdict

SCHEMA_VERSION = 1
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L0_MAX, L1_MAX, BODY_MAX, SUMMARY_MAX, TITLE_MAX = 1500, 3000, 1500, 80, 40   # characters, not bytes
LINE_SUMMARY = 48   # summary length shown on an L1 line; the card keeps the full one
TYPES = {"daily", "experiment", "source", "capability", "topic"}
STATUSES = ["active", "adopted", "trial", "manual", "parked", "blocked", "rejected", "done", "stale"]
LEAD_STATUSES = {"seen", "read", "tried", "adopted", "parked", "rejected", "blocked"}
# 候选：agent 每天投来的「值得试的用法」。只存本机 inbox/picks.jsonl（不提交），做完实验才写进 leads/；见 inbox/README.md
INBOX = "inbox/picks.jsonl"
PICK_VERDICTS = ["优先", "自决", "观察", "暂缓", "不采用"]
PICK_TEXT_MAX = 120    # learn / solves / saves / cost / ask / note / changed 每项上限
REQUIRED = ["id", "type", "title", "status", "date", "updated", "summary"]
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SECRET = re.compile(  # also edit MAINTAINING.md「脱敏」when changing this
    r"(ghp_[A-Za-z0-9]{20,}|github_pat_\w{20,}|\bsk-[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[abp]-[\w-]{10,}"
    r"|-----BEGIN [A-Z ]*PRIVATE KEY"
    r"|/Users/(?!(?:me|you|user|username|name)/)[A-Za-z0-9_.-]+"                   # macOS home
    r"|\b[A-Za-z]:(?:\\+|/)Users(?:\\+|/)(?!(?:me|you|user|username|name|Public)\b)[A-Za-z0-9_.-]+"  # Windows home
    r"|\b(?!(?:open|www|applink|passport|accounts)\.)[a-z0-9-]+\.(?:feishu\.cn|larksuite\.com)\b"  # Feishu/Lark tenant
    r"|\b(?:u|t|ur)-[A-Za-z0-9]{30,}"                                               # Feishu user/tenant/refresh token
    r"|\bcli_[a-z0-9]{16}\b)")                                                       # Feishu app id
SECRET_OK = ("FAKE", "EXAMPLE")   # deliberate canaries in test fixtures
SCAN_SKIP = (".redact.local",)    # the local mapping holds the real values by design
DOMAINS = [  # (folder, one-line description, card glob kind)
    ("topics", "跨领域主题汇总：先看这里，一张卡串起相关实验、来源与线索", "flat"),
    ("daily", "每日调查：当天入选条目、结论和原始采集", "daily"),
    ("experiments", "实验：做法、对照结果与采用决定", "exp"),
    ("capabilities", "能力与取舍：用过哪些工具和方法，为什么采用或放弃", "flat"),
    ("sources", "搜索来源：各平台能回答什么、怎么接入、现在是否可用", "flat"),
    ("leads", "线索账本：看过的每条链接与处理状态（JSONL，追加写）", "leads"),
]
errors = []

def rel(path): return os.path.relpath(path, ROOT).replace(os.sep, "/")

def parse_card(path):
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---\n"):
        errors.append(f"{rel(path)}: missing front matter"); return None
    head, _, body = text[4:].partition("\n---\n")
    meta = {}
    for line in head.splitlines():
        if not line.strip() or line.lstrip().startswith("#"): continue
        k, sep, v = line.partition(":")
        if not sep: errors.append(f"{rel(path)}: bad front matter line: {line}"); continue
        v = v.strip()
        try: meta[k.strip()] = json.loads(v)
        except ValueError:
            if v.startswith("[") and v.endswith("]"): meta[k.strip()] = [x.strip().strip("'\"") for x in v[1:-1].split(",") if x.strip()]
            else: meta[k.strip()] = v.strip("'\"")
    meta["_path"], meta["_body"] = rel(path), body.strip()
    return meta

def validate(c):
    where = c["_path"]
    for k in REQUIRED:
        if not c.get(k): errors.append(f"{where}: missing {k}")
    if c.get("type") not in TYPES: errors.append(f"{where}: type must be one of {sorted(TYPES)}")
    if c.get("status") not in STATUSES: errors.append(f"{where}: status must be one of {STATUSES}")
    for k in ("date", "updated"):
        if c.get(k) and not DATE.match(str(c[k])): errors.append(f"{where}: {k} must be YYYY-MM-DD")
    if len(str(c.get("summary", ""))) > SUMMARY_MAX: errors.append(f"{where}: summary over {SUMMARY_MAX} chars")
    if len(str(c.get("title", ""))) > TITLE_MAX: errors.append(f"{where}: title over {TITLE_MAX} chars")
    if len(c["_body"]) > BODY_MAX: errors.append(f"{where}: body {len(c['_body'])} chars, limit {BODY_MAX}: move detail to raw files")
    for k in ("tags", "topics", "raw", "supersedes"):
        if k in c and not isinstance(c[k], list): errors.append(f"{where}: {k} must be a list")

def load_cards():
    cards = []
    for folder, _, kind in DOMAINS:
        base = os.path.join(ROOT, folder)
        if not os.path.isdir(base) or kind == "leads": continue
        for dirpath, dirs, files in os.walk(base):
            dirs[:] = sorted(d for d in dirs if not d.startswith(("_", ".")))
            depth = rel(dirpath).count("/")
            for f in sorted(files):
                if not f.endswith(".md") or f == "INDEX.md": continue
                is_card = (kind == "flat" and depth == 0) or (kind == "exp" and f == "CARD.md" and depth == 1) \
                    or (kind == "daily" and depth == 2 and re.match(r"^\d{2}\.md$", f))
                if is_card:
                    c = parse_card(os.path.join(dirpath, f))
                    if c: c["_domain"] = folder; validate(c); cards.append(c)
    ids = Counter(c.get("id") for c in cards)
    for i, n in ids.items():
        if n > 1: errors.append(f"duplicate id {i} ({n} cards)")
    return cards

def load_leads():
    rows, latest = [], {}
    for dirpath, dirs, files in os.walk(os.path.join(ROOT, "leads")):
        dirs.sort()
        for f in sorted(files):
            if not f.endswith(".jsonl"): continue
            path = os.path.join(dirpath, f)
            for n, line in enumerate(open(path, encoding="utf-8"), 1):
                if not line.strip(): continue
                try: r = json.loads(line)
                except ValueError: errors.append(f"{rel(path)}:{n}: not valid JSON"); continue
                for k in ("date", "url", "source", "status"):
                    if not r.get(k): errors.append(f"{rel(path)}:{n}: missing {k}")
                if r.get("status") and r["status"] not in LEAD_STATUSES: errors.append(f"{rel(path)}:{n}: status {r['status']}")
                if "verdict" in r:
                    for e in pick_problems(r): errors.append(f"{rel(path)}:{n}: {e}")
                rows.append(r); latest[r.get("key") or r.get("url")] = r
    return rows, latest

def pick_problems(r):
    """Extra fields a candidate (a lead with verdict) must carry; shared with scripts/add_leads.py."""
    p = []
    if not r.get("key"): p.append("pick: missing key")
    if not r.get("title") or len(str(r["title"])) > TITLE_MAX: p.append(f"pick: title missing or over {TITLE_MAX} chars")
    if not isinstance(r.get("score"), int) or not 0 <= r["score"] <= 100: p.append("pick: score must be an integer 0-100")
    if r.get("verdict") not in PICK_VERDICTS: p.append(f"pick: verdict must be one of {PICK_VERDICTS}")
    for k in ("learn", "solves", "saves", "cost", "ask", "note", "changed"):
        if len(str(r.get(k) or "")) > PICK_TEXT_MAX: p.append(f"pick: {k} over {PICK_TEXT_MAX} chars")
    return p

def tracked_files():
    """Files git would commit: tracked plus untracked-but-not-ignored. Falls back to a walk without git."""
    try:
        out = subprocess.run(["git", "-C", ROOT, "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                             capture_output=True, check=True).stdout.decode("utf-8")
        return sorted({f for f in out.split("\0") if f})
    except (OSError, subprocess.CalledProcessError):
        files = []
        for dirpath, dirs, names in os.walk(ROOT):
            dirs[:] = [d for d in dirs if d != ".git"]
            files += [rel(os.path.join(dirpath, n)) for n in names]
        return sorted(files)

def scan_secrets():
    """Check what would be uploaded: every text file after scripts/redact.py's local mapping is applied."""
    sys.dont_write_bytecode = True
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    import redact
    pairs = redact.load_pairs()
    for f in tracked_files():
        if f in SCAN_SKIP: continue
        path = os.path.join(ROOT, f)
        if not os.path.isfile(path): continue
        data = open(path, "rb").read()
        if b"\0" in data[:8192]: continue   # binary
        text = redact.clean(data, pairs).decode("utf-8", "replace")
        for n, line in enumerate(text.splitlines(), 1):
            for m in SECRET.finditer(line):
                if not any(ok in m.group(0) for ok in SECRET_OK):
                    errors.append(f"{f}:{n}: looks like a secret, local home path or Feishu tenant data: {m.group(0)[:40]}"
                                  " (remove it, or map it in .redact.local; see MAINTAINING.md)")
                    break

def link(c, from_dir):
    return os.path.relpath(c["_path"], from_dir).replace(os.sep, "/")

def line(c, from_dir, with_status=True):
    s = f" · {c['status']}" if with_status else ""
    summ = c["summary"] if len(c["summary"]) <= LINE_SUMMARY else c["summary"][:LINE_SUMMARY - 1] + "…"
    return f"- [{c['title']}]({link(c, from_dir)}){s} · {c['date']} — {summ}"

def entry(c, from_dir):
    return {k: c.get(k) for k in ("id", "title", "status", "date", "updated", "summary", "tags", "topics")} | {"path": link(c, from_dir)}

HEAD = "<!-- generated by scripts/build_index.py: do not edit; edit cards and rerun -->\n"
out = {}  # rel path -> content

def emit(path, text, limit=None):
    if limit and len(text) > limit: errors.append(f"{path}: {len(text)} chars, limit {limit}: split the domain or shorten summaries")
    out[path] = text

def emit_json(path, obj): out[path] = json.dumps(obj, ensure_ascii=False, indent=1) + "\n"

def by_status_index(folder, desc, cards, topic_counts):
    cards = sorted(cards, key=lambda c: (STATUSES.index(c["status"]), c["updated"]), reverse=False)
    groups = defaultdict(list)
    for c in cards: groups[c["status"]].append(c)
    for g in groups.values(): g.sort(key=lambda c: c["updated"], reverse=True)
    def extra(c): return f" · {topic_counts.get(c['id'].split('/', 1)[-1], 0)} 张相关卡" if folder == "topics" else ""
    body = [f"# {folder}\n", f"{desc}。共 {len(cards)} 张卡，按状态分组，组内最新在前。读卡片前先看这里的一句话。\n"]
    for st in STATUSES:
        if st in groups:
            body.append(f"## {st}（{len(groups[st])}）\n")
            body += [line(c, folder, False) + extra(c) for c in groups[st]]
            body.append("")
    text = HEAD + "\n".join(body)
    if len(text) <= L1_MAX:
        emit(f"{folder}/INDEX.md", text, L1_MAX)
    else:  # too long for one L1 file: L1 lists status groups, each group gets its own sub-index
        top = [f"# {folder}\n", f"{desc}。共 {len(cards)} 张卡，太多放不进一页，按状态分到子索引。\n"]
        for st in STATUSES:
            if st not in groups: continue
            g = groups[st]
            sub = HEAD + f"# {folder} · {st}\n\n上一层：[{folder}](../INDEX.md)\n\n" + "\n".join(line(c, f"{folder}/_index", False) + extra(c) for c in g) + "\n"
            if len(sub) > L1_MAX:  # still too long: one more level, by month
                months = defaultdict(list)
                for c in g: months[c["date"][:7]].append(c)
                rows = []
                for ym, mg in sorted(months.items(), reverse=True):
                    head = HEAD + f"# {folder} · {st} · {ym}\n\n上一层：[{st}]({st}.md)\n\n"
                    pages, cur = [], []
                    for c in mg:  # greedy pages so every file stays under L1_MAX
                        cand = cur + [line(c, f"{folder}/_index", False) + extra(c)]
                        if cur and len(head) + len("\n".join(cand)) + 20 > L1_MAX: pages.append(cur); cur = cand[-1:]
                        else: cur = cand
                    pages.append(cur)
                    names = [f"{st}-{ym}.md"] if len(pages) == 1 else [f"{st}-{ym}-{i}.md" for i in range(1, len(pages) + 1)]
                    for name, pg in zip(names, pages):
                        emit(f"{folder}/_index/{name}", head + "\n".join(pg) + "\n", L1_MAX)
                    rows.append(f"- {ym}（{len(mg)}）：" + "、".join(f"[第 {i} 页]({n})" for i, n in enumerate(names, 1))
                                + "；" + "、".join(c["title"] for c in mg[:3]) + (" 等" if len(mg) > 3 else ""))
                sub = HEAD + f"# {folder} · {st}\n\n上一层：[{folder}](../INDEX.md)。按月分：\n\n" + "\n".join(rows) + "\n"
            emit(f"{folder}/_index/{st}.md", sub, L1_MAX)
            names = "、".join(c["title"] for c in g[:3])
            top.append(f"- [{st}](_index/{st}.md)（{len(g)}）：{names}{' 等' if len(g) > 3 else ''}")
        emit(f"{folder}/INDEX.md", HEAD + "\n".join(top) + "\n", L1_MAX)
    emit_json(f"{folder}/index.json", {"schema_version": SCHEMA_VERSION, "domain": folder, "cards": [entry(c, folder) for c in cards]})

def daily_index(desc, cards):
    cards = sorted(cards, key=lambda c: c["date"], reverse=True)
    months = defaultdict(list)
    for c in cards: months[c["date"][:7]].append(c)
    for ym, g in months.items():
        y, m = ym.split("-")
        d = f"daily/{y}/{m}"
        text = HEAD + f"# daily · {ym}\n\n上一层：[daily](../../INDEX.md)。每天一行，点进去是当天卡片，卡片里有全文和原始采集的路径。\n\n" + "\n".join(line(c, d, False) for c in g) + "\n"
        emit(f"{d}/INDEX.md", text, L1_MAX)
        emit_json(f"{d}/index.json", {"schema_version": SCHEMA_VERSION, "month": ym, "cards": [entry(c, d) for c in g]})
    recent = cards[:10]
    body = [f"# daily\n", f"{desc}。共 {len(cards)} 天。\n", "## 最近 10 天\n"] + [line(c, "daily", False) for c in recent]
    body += ["", "## 按月\n"] + [f"- [{ym}]({ym[:4]}/{ym[5:]}/INDEX.md)（{len(g)} 天）" for ym, g in sorted(months.items(), reverse=True)]
    emit("daily/INDEX.md", HEAD + "\n".join(body) + "\n", L1_MAX)
    emit_json("daily/index.json", {"schema_version": SCHEMA_VERSION, "domain": "daily",
                                   "months": {ym: f"{ym[:4]}/{ym[5:]}/index.json" for ym in months}, "recent": [entry(c, "daily") for c in recent]})

def leads_index(desc, rows, latest):
    vals = list(latest.values())
    st, src = Counter(r.get("status") for r in vals), Counter(r.get("source") for r in vals)
    shards = sorted({f"{r['date'][:4]}/{r['date'][5:7]}.jsonl" for r in rows if r.get("date")})
    recent = sorted(vals, key=lambda r: r.get("date", ""), reverse=True)[:15]
    def short(s, n): s = re.sub(r"\s+", " ", str(s or "")); return s if len(s) <= n else s[:n - 1] + "…"
    body = [f"# leads\n", f"{desc}。{len(rows)} 行，{len(vals)} 条不同线索（同 key 以最后一行为准）。查重用 `grep` 搜 key 或网址，不要整份读。\n",
            "## 状态\n", "、".join(f"{k} {v}" for k, v in sorted(st.items())), "", "## 来源前 10\n",
            "、".join(f"{k} {v}" for k, v in src.most_common(10)), "", "## 最近 15 条\n"]
    body += [f"- {r.get('date')} · {r.get('status')} · [{short(r.get('key') or r.get('url'), 40)}]({r.get('url')}) — {short(r.get('note') or r.get('changed'), 40)}" for r in recent]
    body += ["", "## 分片（L3）\n"] + [f"- [{s}]({s})" for s in shards]
    emit("leads/INDEX.md", HEAD + "\n".join(body) + "\n", L1_MAX)
    emit_json("leads/index.json", {"schema_version": SCHEMA_VERSION, "domain": "leads", "rows": len(rows), "leads": len(vals),
                                   "status": dict(st), "shards": shards})

def load_inbox():
    """Local-only candidates (gitignored). Absent on CI and on machines that never received any."""
    path, latest = os.path.join(ROOT, INBOX), {}
    if not os.path.exists(path): return latest
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        if not line.strip(): continue
        try: r = json.loads(line)
        except ValueError: errors.append(f"{INBOX}:{n}: not valid JSON"); continue
        for e in pick_problems(r): errors.append(f"{INBOX}:{n}: {e}")
        latest[r.get("key") or r.get("url")] = r
    return latest

def short(s, n): s = re.sub(r"\s+", " ", str(s or "")); return s if len(s) <= n else s[:n - 1] + "…"

def picks_index(picks):
    """inbox/INDEX.md (local only): candidates grouped by what they wait on. Latest row per key only."""
    open_ = [r for r in picks if r.get("status") in ("seen", "read", "parked")]
    by_score = lambda rs: sorted(rs, key=lambda r: (r.get("score") or 0, r.get("date", "")), reverse=True)
    def line(r, extra=""):
        ref = f"#{r['ref']} " if r.get("ref") else ""
        return f"- {ref}[{short(r.get('title'), 40)}]({r.get('url')}) · {r.get('score')} 分 · {r.get('source')} · {r.get('date')}{extra}"
    groups = [
        ("等你点头", [r for r in open_ if r.get("ask")], lambda r: f" — 要你：{short(r['ask'], 50)}"),
        ("可以直接试（已同意或 agent 自决）", [r for r in open_ if not r.get("ask") and r.get("verdict") in ("优先", "自决")],
         lambda r: f" — {short(r.get('note') or r.get('learn'), 40)}"),
        ("观察 / 暂缓", [r for r in open_ if not r.get("ask") and r.get("verdict") in ("观察", "暂缓")],
         lambda r: f" — {short(r.get('reopen') or r.get('note'), 40)}"),
    ]
    body = ["# 候选（只在本机）\n", "agent 每天投来的 AI 工具进阶用法（Muse 每日候选等），存在 `picks.jsonl`，不提交。"
            "同一链接以最后一行为准。做完实验写成卡片后才进 `leads/` 并提交。规范见 [README.md](README.md)。\n"]
    for name, rs, extra in groups:
        if not rs: continue
        rs = by_score(rs)
        body += [f"## {name}（{len(rs)}）\n"] + [line(r, extra(r)) for r in rs[:10]]
        if len(rs) > 10: body.append(f"- 另有 {len(rs) - 10} 条，看 `picks.jsonl`")
        body.append("")
    done = sorted((r for r in picks if r not in open_), key=lambda r: r.get("date", ""), reverse=True)
    if done:
        body += [f"## 已有结果（{len(done)}，最近 8 条）\n"] + [line(r, f" · {r.get('status')} — {short(r.get('changed') or r.get('note'), 40)}") for r in done[:8]]
    emit("inbox/INDEX.md", HEAD + "\n".join(body).rstrip() + "\n", L1_MAX)

def main():
    check = "--check" in sys.argv
    cards = load_cards()
    rows, latest = load_leads()
    inbox = load_inbox()
    if inbox: picks_index(list(inbox.values()))
    by_domain = defaultdict(list)
    for c in cards: by_domain[c["_domain"]].append(c)
    topic_counts = Counter(t for c in cards for t in (c.get("topics") or []))
    summary = []
    for folder, desc, kind in DOMAINS:
        g = by_domain.get(folder, [])
        if kind == "daily": daily_index(desc, g)
        elif kind == "leads": leads_index(desc, rows, latest)
        else: by_status_index(folder, desc, g, topic_counts)
        n = len(latest) if kind == "leads" else len(g)
        upd = max([r.get("date", "") for r in rows] if kind == "leads" else [c["updated"] for c in g] or [""])
        summary.append((folder, desc, n, upd))
    newest = max([c["updated"] for c in cards] or ["0000-00-00"])
    cutoff = (date.fromisoformat(newest) - timedelta(days=7)).isoformat() if newest != "0000-00-00" else newest
    recent = sorted((c for c in cards if c["updated"] >= cutoff), key=lambda c: c["updated"], reverse=True)[:8]
    l0 = [HEAD + "# ai-atlas", "",
          "公开的 AI / agent 技术知识库，由 [ai-radar](https://github.com/GGbondhzh/ARader) 每天写入。",
          "读法：本页 → 一个领域的 INDEX.md → 卡片（结论）→ 卡片里 raw 指向的原文。每层只读一个文件；卡片够用就不要打开原文。写入规则见 [AGENTS.md](AGENTS.md)。", "",
          "| 领域 | 内容 | 条目 | 最近更新 |", "| --- | --- | --- | --- |"]
    l0 += [f"| [{f}]({f}/INDEX.md) | {d} | {n} | {u} |" for f, d, n, u in summary]
    l0 += ["", "## 最近更新", ""] + [f"- [{c['title']}]({c['_path']}) · {c['updated']}" for c in recent]
    emit("INDEX.md", "\n".join(l0) + "\n", L0_MAX)
    emit_json("index.json", {"schema_version": SCHEMA_VERSION, "domains": [{"domain": f, "entry": f"{f}/index.json", "count": n, "updated": u} for f, _, n, u in summary]})

    stale = []
    for path, text in sorted(out.items()):
        full = os.path.join(ROOT, path)
        old = open(full, encoding="utf-8").read() if os.path.exists(full) else None
        if old != text:
            stale.append(path)
            if not check:
                os.makedirs(os.path.dirname(full), exist_ok=True)
                with open(full, "w", encoding="utf-8") as fh: fh.write(text)
    # generated files that no longer have a source (e.g. a status group emptied out)
    for folder, _, _ in DOMAINS:
        sub = os.path.join(ROOT, folder, "_index")
        if os.path.isdir(sub):
            for f in os.listdir(sub):
                p = f"{folder}/_index/{f}"
                if p not in out:
                    stale.append(p)
                    if not check: os.remove(os.path.join(ROOT, p))
    scan_secrets()
    for e in errors: print("ERROR", e, file=sys.stderr)
    if check and stale: print("STALE (run python3 scripts/build_index.py):", *stale, sep="\n  ", file=sys.stderr)
    print(f"{len(cards)} cards, {len(latest)} leads, {len(out)} index files, {len(stale)} {'stale' if check else 'rewritten'}, {len(errors)} errors")
    sys.exit(1 if errors or (check and stale) else 0)

if __name__ == "__main__":
    main()
