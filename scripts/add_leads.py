#!/usr/bin/env python3
"""Record candidates (leads with a verdict) from any agent.

  python3 scripts/add_leads.py batch.json --source Muse --by agy            daily intake -> inbox/picks.jsonl (local only, never committed)
  python3 scripts/add_leads.py result.json --source Muse --by agy --ledger  after an experiment -> leads/YYYY/MM.jsonl (committed)
  add --date YYYY-MM-DD to backdate, --dry-run to only check.

--source: who found the candidates (Muse, Claude, Codex ...). --by: the agent writing them.
--ledger rows need status tried/adopted/rejected/blocked, "changed", and "card": the experiments/ or capabilities/ card path.

batch.json is a JSON list. Each item needs "url"; a new candidate also needs title, score, verdict.
For an update, give only url plus what changed (status, changed, ask, note ...): the rest is carried
over from the latest row for that link. Items identical to the latest row are skipped.
Field rules: inbox/README.md. Standard library only, no network.
"""
import hashlib, json, os, re, sys
from datetime import date
from urllib.parse import urlsplit, parse_qsl, urlencode

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_index as bi   # shared constants and candidate field checks

FIELDS = ["ref", "title", "score", "verdict", "status", "learn", "solves", "saves", "cost", "ask",
          "note", "changed", "card", "reopen", "via", "topics"]
LEDGER_STATUSES = {"tried", "adopted", "rejected", "blocked"}
DROP_QUERY = re.compile(r"^(utm_|ref$|ref_src$|source$|s$|t$|si$|fbclid$|gclid$)")

def make_key(url):
    """Same key style as the existing ledger: gh:owner/repo, gh-rel:owner/repo@tag, reddit:id, paper:id, else host/path."""
    u = urlsplit(url.strip())
    host = u.netloc.lower().removeprefix("www.").removeprefix("m.")
    parts = [p for p in u.path.split("/") if p]
    if host == "github.com" and len(parts) >= 2:
        if len(parts) >= 5 and parts[2] == "releases" and parts[3] == "tag":
            return f"gh-rel:{parts[0].lower()}/{parts[1].lower()}@{parts[4]}"
        return f"gh:{parts[0].lower()}/{parts[1].lower()}"
    if host.endswith("reddit.com") and "comments" in parts and parts.index("comments") + 1 < len(parts):
        return f"reddit:{parts[parts.index('comments') + 1]}"
    if host in ("arxiv.org", "huggingface.co") and len(parts) >= 2 and parts[0] in ("abs", "pdf", "papers"):
        return f"paper:{parts[1].removesuffix('.pdf')}"
    query = urlencode([(k, v) for k, v in parse_qsl(u.query) if not DROP_QUERY.match(k)])
    return host + ("/" + "/".join(parts) if parts else "") + (f"?{query}" if query else "")

def latest_rows():
    """Latest row per key over the committed ledger, then the local inbox (newer intake wins)."""
    paths = []
    for dirpath, dirs, files in os.walk(os.path.join(bi.ROOT, "leads")):
        dirs.sort(); paths += [os.path.join(dirpath, f) for f in sorted(files) if f.endswith(".jsonl")]
    inbox = os.path.join(bi.ROOT, bi.INBOX)
    if os.path.exists(inbox): paths.append(inbox)
    latest = {}
    for path in paths:
        for line in open(path, encoding="utf-8"):
            if line.strip():
                r = json.loads(line); latest[r.get("key") or r.get("url")] = r
    return latest

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    def opt(name, default=None):
        if name not in sys.argv: return default
        v = sys.argv[sys.argv.index(name) + 1]; args.remove(v); return v
    day, source, by = opt("--date", date.today().isoformat()), opt("--source"), opt("--by")
    if len(args) != 1 or not bi.DATE.match(day) or not source or not by: sys.exit(__doc__)
    ledger = "--ledger" in sys.argv
    items = json.load(sys.stdin if args[0] == "-" else open(args[0], encoding="utf-8"))
    latest, rows, problems = latest_rows(), [], []
    for n, item in enumerate(items, 1):
        unknown = set(item) - set(FIELDS) - {"url"}
        if unknown: problems.append(f"item {n}: unknown fields {sorted(unknown)}"); continue
        if not item.get("url", "").startswith("http"): problems.append(f"item {n}: url missing"); continue
        key = make_key(item["url"])
        old = latest.get(key)
        row = {k: v for k, v in (old or {}).items() if k not in ("id", "date", "by")}
        if old and "verdict" not in old:   # a link already logged as a plain lead becomes a candidate
            row = {k: v for k, v in row.items() if k in ("url", "topics")}
        row.update({"key": key, "url": row.get("url") or item["url"], "source": row.get("source") or source})
        row.update({k: v for k, v in item.items() if k != "url"})
        row.setdefault("status", "rejected" if row.get("verdict") == "不采用" else "read")
        row = {k: v for k, v in row.items() if v not in ("", None, [])}
        if old and {k: v for k, v in old.items() if k not in ("id", "date", "by")} == row:
            print(f"skip (no change): {key}"); continue
        bad = bi.pick_problems(row) + ([f"status {row['status']}"] if row["status"] not in bi.LEAD_STATUSES else [])
        if ledger:
            if row["status"] not in LEDGER_STATUSES: bad.append(f"--ledger needs status in {sorted(LEDGER_STATUSES)}")
            if not row.get("changed"): bad.append("--ledger needs changed: what the experiment found")
            if not row.get("card") or not os.path.isfile(os.path.join(bi.ROOT, row["card"])): bad.append("--ledger needs card: an existing card path")
        if bad: problems.append(f"item {n} ({key}): " + "; ".join(bad)); continue
        out = {"id": "lead/" + hashlib.sha1(key.encode()).hexdigest()[:10], "date": day}
        out.update({k: row[k] for k in ["key", "url", "source", "status"] + FIELDS if k in row})
        out["by"] = by
        rows.append(out); latest[key] = out
        print(f"{'update' if old else 'new'}: {key} · {out['status']} · {out.get('verdict')}")
    if problems: sys.exit("nothing written:\n  " + "\n  ".join(problems))
    shard = os.path.join(bi.ROOT, "leads", day[:4], f"{day[5:7]}.jsonl") if ledger else os.path.join(bi.ROOT, bi.INBOX)
    if rows and "--dry-run" not in sys.argv:
        os.makedirs(os.path.dirname(shard), exist_ok=True)
        with open(shard, "a", encoding="utf-8") as fh:
            for r in rows: fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{len(rows)} rows {'would be ' if '--dry-run' in sys.argv else ''}appended to {bi.rel(shard)}")

if __name__ == "__main__":
    main()
