#!/usr/bin/env python3
"""本地写全、上传脱敏：git 过滤器，按本机对照表替换敏感值。

对照表 .redact.local 放在仓库根目录，已被 .gitignore 忽略，永远不提交。每行一条：

    真实值 => 占位符        # 例：你的租户.feishu.cn => <FEISHU_TENANT>.feishu.cn

提交时（clean）把真实值换成占位符，仓库和 GitHub 上只有占位符；
检出时（smudge）把占位符换回真实值，本机文件保持完整。没有对照表的机器原样通过。

  python3 scripts/redact.py install     本仓库启用过滤器（只写 .git/config，每台机器一次）
  python3 scripts/redact.py clean       stdin 脱敏到 stdout
  python3 scripts/redact.py smudge      stdin 还原到 stdout
  python3 scripts/redact.py process     git 长驻过滤协议（install 会配好，不用手动跑）

只用 Python 标准库。占位符要各不相同，否则检出时无法确定换回哪个值。
"""
import os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP_FILE = os.path.join(ROOT, ".redact.local")


def load_pairs(path=MAP_FILE):
    """读对照表，返回 [(真实值, 占位符)] 字节对。文件不存在时返回空表。"""
    pairs = []
    if not os.path.exists(path):
        return pairs
    for n, raw in enumerate(open(path, encoding="utf-8"), 1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        real, sep, ph = line.partition("=>")
        real, ph = real.strip(), ph.split("  #")[0].strip()
        if not sep or not real or not ph:
            sys.exit(f".redact.local:{n}: 格式应为「真实值 => 占位符」")
        if real in ph:
            sys.exit(f".redact.local:{n}: 占位符不能包含真实值")
        pairs.append((real.encode("utf-8"), ph.encode("utf-8")))
    phs = [p for _, p in pairs]
    if len(set(phs)) != len(phs):
        sys.exit(".redact.local: 占位符有重复，检出时无法还原")
    return pairs


def clean(data, pairs):
    for real, ph in sorted(pairs, key=lambda p: -len(p[0])):
        data = data.replace(real, ph)
    return data


def smudge(data, pairs):
    for real, ph in sorted(pairs, key=lambda p: -len(p[1])):
        data = data.replace(ph, real)
    return data


# ---- git long-running filter protocol (gitattributes "filter.<driver>.process") ----

def _read_pkt(f):
    head = f.read(4)
    if not head:
        return None          # EOF
    size = int(head, 16)
    if size == 0:
        return b""           # flush
    return f.read(size - 4)


def _read_text_list(f):
    out = []
    while True:
        pkt = _read_pkt(f)
        if pkt is None:
            return None
        if pkt == b"":
            return out
        out.append(pkt.rstrip(b"\n").decode())


def _write_pkt(f, data):
    f.write(b"%04x" % (len(data) + 4) + data)


def _flush(f):
    f.write(b"0000")
    f.flush()


def process(pairs):
    rd, wr = sys.stdin.buffer, sys.stdout.buffer
    if _read_text_list(rd) != ["git-filter-client", "version=2"]:
        sys.exit("redact.py: 不认识的过滤协议握手")
    _write_pkt(wr, b"git-filter-server\n"); _write_pkt(wr, b"version=2\n"); _flush(wr)
    caps = _read_text_list(rd) or []
    for cap in ("clean", "smudge"):
        if f"capability={cap}" in caps:
            _write_pkt(wr, f"capability={cap}\n".encode())
    _flush(wr)
    while True:
        headers = _read_text_list(rd)
        if headers is None:
            return
        cmd = dict(h.split("=", 1) for h in headers if "=" in h).get("command")
        chunks = []
        while True:
            pkt = _read_pkt(rd)
            if pkt is None:
                return
            if pkt == b"":
                break
            chunks.append(pkt)
        data = b"".join(chunks)
        data = clean(data, pairs) if cmd == "clean" else smudge(data, pairs) if cmd == "smudge" else data
        _write_pkt(wr, b"status=success\n"); _flush(wr)
        for i in range(0, len(data), 65516):
            _write_pkt(wr, data[i:i + 65516])
        _flush(wr)
        _flush(wr)   # empty list: keep status=success


def install():
    py = sys.executable or "python3"
    script = "scripts/redact.py"
    for k, v in (("filter.redact.process", f'"{py}" {script} process'),
                 ("filter.redact.clean", f'"{py}" {script} clean'),
                 ("filter.redact.smudge", f'"{py}" {script} smudge')):
        subprocess.run(["git", "-C", ROOT, "config", k, v], check=True)
    print("已启用 redact 过滤器。对照表写在 .redact.local；改完对照表后执行：")
    print("  git add --renormalize .    让已改动的文件按新对照表脱敏")


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "install":
        return install()
    if mode not in ("clean", "smudge", "process"):
        sys.exit(__doc__)
    pairs = load_pairs()
    if mode == "process":
        return process(pairs)
    data = sys.stdin.buffer.read()
    sys.stdout.buffer.write(clean(data, pairs) if mode == "clean" else smudge(data, pairs))


if __name__ == "__main__":
    main()
