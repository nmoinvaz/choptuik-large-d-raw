#!/usr/bin/env python3
"""Does each number a branch's notes quote appear in a file of main or of the raw-data repository?

usage: quoted_numbers.py CODE_REPO BASE_REF HEAD_REF RAW_REPO RAW_REF OUT.json NOTE.md ...
       quoted_numbers.py --selftest

Note tokens: decimals with three or more digits after the point, and mantissa-exponent forms, in the lines HEAD_REF
adds over BASE_REF in the given notes. A token with d significant digits matches a corpus value c when
|c| is within one unit of its last digit (rounding and truncation both pass). Corpus: BASE_REF's text files, the
stack's own non-note files, and the raw folders of the issues the notes cite (I1071-sprite excluded: it quotes the
branches). Signs are ignored.

Many corpus values lie in any short interval, so a hit of a few digits says little. Each token set is therefore run
twice, as written and scaled by two arbitrary factors (the control, which has no true source); the control's hit rate
by digit count says which counts decide anything. A token whose digit count has a control rate above CTL_MAX is
undecidable by value and is traced by the path its note cites instead.
"""
import collections
import json
import math
import re
import subprocess
import sys

import numpy as np

TOK = re.compile(r"(?<![\w.])-?\d+\.\d{3,}(?:[eE][+-]?\d+)?|(?<![\w.])-?\d(?:\.\d+)?[eE][+-]?\d+")
VAL = re.compile(r"(?<![\w.])-?\d+\.\d+(?:[eE][+-]?\d+)?|(?<![\w.])-?\d+[eE][+-]?\d+")
TEXT = (".md", ".csv", ".json", ".jsonl", ".txt", ".py", ".tex", ".sh", ".log", ".tsv", ".out")
RAW_FOLDERS = ("I1025-", "I1083-", "I1085-", "I1101-", "I1102-", "I1103-", "I1105-", "I1110-", "I1111-", "I1112-", "I1115-", "I1116-", "I660-", "I810-", "I811-")
FACTORS = (1.0937, 0.8641)
CTL_MAX = 0.05


def sigdigits(t):
    """(digits written, value) of a token; trailing zeros of the mantissa count as written"""
    m = re.match(r"-?(\d+)(?:\.(\d*))?(?:[eE]([+-]?\d+))?$", t)
    ip, fp, ex = m.group(1), m.group(2) or "", int(m.group(3) or 0)
    digs = (ip + fp).lstrip("0")
    d = max(len(digs), 1)
    return d, abs(float(t))


def interval(v, d):
    """[lo, hi]: v plus or minus one unit of the last of d digits"""
    if v == 0:
        return 0.0, 0.0
    u = 10.0 ** (math.floor(math.log10(v)) - d + 1)
    return v - u * (1 + 1e-9), v + u * (1 + 1e-9)


def git_blobs(repo, ref, keep):
    """(path, bytes) of the text blobs of ref that keep(path) accepts, streamed"""
    ls = subprocess.run(["git", "-C", repo, "ls-tree", "-r", "-l", "-z", ref], capture_output=True).stdout.split(b"\0")
    want = []
    for e in ls:
        if not e:
            continue
        meta, path = e.decode("utf-8", "replace").split("\t", 1)
        size = int(meta.split()[3])
        if path.endswith(TEXT) and keep(path) and size < 400e6:
            want.append(path)
    p = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    import threading

    def feed():
        for w in want:
            p.stdin.write(f"{ref}:{w}\n".encode())
        p.stdin.close()
    threading.Thread(target=feed, daemon=True).start()
    for w in want:
        hdr = p.stdout.readline().split()
        if len(hdr) < 3:
            continue
        data = p.stdout.read(int(hdr[2]))
        p.stdout.read(1)
        yield w, data
    p.wait()


def scan(corpus, lo, hi, first, label):
    """first[i] = (label, path) of the first corpus file with a value in [lo[i], hi[i]]"""
    nfiles = ntok = 0
    for path, data in corpus:
        nfiles += 1
        a = np.fromiter((abs(float(t)) for t in VAL.findall(data.decode("utf-8", "replace"))), dtype=float)
        ntok += a.size
        if not a.size:
            continue
        a.sort()
        j = np.searchsorted(a, lo, "left")
        ok = (j < a.size) & (a[np.minimum(j, a.size - 1)] <= hi)
        for i in np.nonzero(ok)[0]:
            if first[i] is None:
                first[i] = (label, path)
    sys.stderr.write(f"{label}: {nfiles} files, {ntok} values\n")


def note_tokens(repo, base, head, notes):
    toks = {}
    for n in notes:
        diff = subprocess.run(["git", "-C", repo, "diff", "-U0", base, head, "--", n], capture_output=True, text=True).stdout
        for ln in diff.splitlines():
            if ln.startswith("+") and not ln.startswith("+++"):
                for t in TOK.findall(ln):
                    toks.setdefault(t, n)
    return toks


def run(a):
    repo, base, head, raw, rawref, out = a[:6]
    notes = a[6:]
    toks = note_tokens(repo, base, head, notes)
    keys = []
    for t, n in toks.items():
        d, v = sigdigits(t)
        if v > 0:
            keys.append((t, n, d, v, "real"))
            for k, f in enumerate(FACTORS):
                w = float(f"{v * f:.{d}g}")
                keys.append((t, n, d, w, f"ctl{k}"))
    lo = np.array([interval(k[3], k[2])[0] for k in keys])
    hi = np.array([interval(k[3], k[2])[1] for k in keys])
    first = [None] * len(keys)
    stack_files = set(subprocess.run(["git", "-C", repo, "diff", "--name-only", base, head], capture_output=True,
                                     text=True).stdout.split())
    scan(git_blobs(repo, base, lambda p: True), lo, hi, first, "main")
    scan(((p, d) for p, d in git_blobs(repo, head, lambda p: p in stack_files) if p not in notes), lo, hi, first, "stack")
    scan(git_blobs(raw, rawref, lambda p: p.startswith(RAW_FOLDERS)), lo, hi, first, "raw")
    rows = [dict(token=k[0], note=k[1], d=k[2], kind=k[4], hit=first[i]) for i, k in enumerate(keys)]
    json.dump(rows, open(out, "w"), indent=0)
    report(rows)


def report(rows):
    by = collections.defaultdict(lambda: collections.Counter())
    for r in rows:
        dd = min(r["d"], 12)
        by[(dd, "ctl" if r["kind"].startswith("ctl") else "real")]["n"] += 1
        if r["hit"]:
            by[(dd, "ctl" if r["kind"].startswith("ctl") else "real")]["hit"] += 1
    print(f"{'digits':>6} {'tokens':>7} {'real hit':>9} {'control hit':>12}  decidable")
    ok = {}
    for dd in sorted({k[0] for k in by}):
        r, c = by[(dd, "real")], by[(dd, "ctl")]
        cr = c["hit"] / c["n"] if c["n"] else 0
        ok[dd] = cr <= CTL_MAX
        print(f"{dd:>6} {r['n']:>7} {r['hit']:>9} {cr:>11.1%}  {'yes' if ok[dd] else 'no'}")
    miss = [r for r in rows if r["kind"] == "real" and not r["hit"] and ok[min(r["d"], 12)]]
    print(f"\nnot found at a decidable digit count: {len(miss)}")
    for r in sorted(miss, key=lambda r: (r["note"], -r["d"])):
        print(f"  {r['note']}  {r['token']}  ({r['d']} digits)")
    und = [r for r in rows if r["kind"] == "real" and not ok[min(r["d"], 12)]]
    print(f"\nundecidable by value (control rate above {CTL_MAX:.0%}): {len(und)} tokens, "
          f"{sum(1 for r in und if r['hit'])} with a chance-level hit")
    cat = collections.Counter(r["hit"][0] for r in rows if r["kind"] == "real" and r["hit"] and ok[min(r["d"], 12)])
    print("decidable hits by corpus:", dict(cat))


def selftest():
    """a planted corpus through scan(): a rounded and a truncated source hit, a near miss and an absent value do not"""
    corpus = [("a.log", b'{"x": 0.98497669121, "y": 2.8049e-4}'), ("b.log", b"0.9849778 and 3.1e-9")]
    toks = ["0.98497669", "0.98497670", "2.80e-4", "0.98497660", "2.83e-4", "0.5555555"]
    pr = [sigdigits(t) for t in toks]
    lo = np.array([interval(v, d)[0] for d, v in pr])
    hi = np.array([interval(v, d)[1] for d, v in pr])
    first = [None] * len(toks)
    scan(iter(corpus), lo, hi, first, "t")
    got = [f is not None for f in first]
    want = [True, True, True, False, False, False]
    print(f"controls: hit pattern {got}, wanted {want}")
    return 0 if got == want else 1


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(selftest())
    run(sys.argv[1:])
