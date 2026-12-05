#!/usr/bin/env python3
"""Identifier survival: do the names a branch adds exist in main?

usage: idcheck.py REPO MAINREF ANALYSIS.json OUT.json
Ids: python def/class names, rust fn/struct/enum/trait names, --flags, markdown headings (all >= 6 chars).
Branch side: ids on lines added over the merge base in the files its '+' commits touched.
Main side: the same ids anywhere in main's text files (tree at MAINREF).
"""
import sys, re, json, subprocess, collections

PAT = [re.compile(r"\bdef\s+([A-Za-z_]\w{5,})\s*\("), re.compile(r"\bclass\s+([A-Za-z_]\w{5,})\b"),
       re.compile(r"\b(?:pub\s+)?(?:fn|struct|enum|trait)\s+([A-Za-z_]\w{5,})\b"),
       re.compile(r"(--[a-z][a-z0-9_-]{4,})"), re.compile(r"^(#{1,4} .{6,})$")]


def ids_of(text):
    out = set()
    for ln in text.splitlines():
        for p in PAT:
            for m in p.findall(ln):
                out.add(m.strip())
    return out


def batch(repo):
    return subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)


def get(p, spec):
    p.stdin.write(spec.encode() + b"\n"); p.stdin.flush()
    h = p.stdout.readline().split()
    if len(h) < 3 or h[1] != b"blob":
        return None
    d = p.stdout.read(int(h[2])); p.stdout.read(1)
    return d if b"\x00" not in d[:8000] else None


def main():
    repo, mainref, ana, out = sys.argv[1:5]
    A = json.load(open(ana))
    p = batch(repo)
    ents = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "-z", mainref], capture_output=True).stdout.decode().split("\0")
    mainids = collections.defaultdict(set)   # id -> files (first 2)
    for e in ents:
        if not e: continue
        meta, path = e.split("\t", 1)
        sha = meta.split()[2]
        d = get(p, sha)
        if d is None or len(d) > 3_000_000: continue
        for i in ids_of(d.decode("utf-8", "replace")):
            if len(mainids[i]) < 2: mainids[i].add(path)
    sys.stderr.write(f"main ids: {len(mainids)}\n")
    res = {}
    for b, r in A.items():
        if "error" in r: continue
        mb = r["mb"]; bids = {}
        for path, v in r["files"].items():
            if v["kind"] not in ("text",): continue
            B = get(p, f"{b}:{path}")
            if B is None: continue
            M = get(p, f"{mb}:{path}") or b""
            new = ids_of(B.decode("utf-8", "replace")) - ids_of(M.decode("utf-8", "replace"))
            for i in new: bids.setdefault(i, path)
        miss = sorted((i for i in bids if i not in mainids), key=len, reverse=True)
        res[b] = dict(n_ids=len(bids), n_in_main=len(bids) - len(miss),
                      missing_ex=[(i, bids[i]) for i in miss[:8]])
    json.dump(res, open(out, "w"), indent=1)

main()
