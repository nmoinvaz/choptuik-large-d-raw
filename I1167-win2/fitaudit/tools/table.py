"""table.py: one row per audited script from every batch: the command, the audit of the plain run, the swap run, the quoted digits, the verdicts."""
import collections, glob, json, math, os, re, statistics, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
REPO = "D:/choptuik-i1167"
U = 2.0 ** -53
line = re.compile(r"fit_audit: (\w+)\s+(\(.*?\))\s+cond\s+(\S+)\s+float64 vs double-double\s+(\S+)\s+at (\S+)")
na = re.compile(r"fit_audit: (\w+)\s+(\(.*?\)) not audited \((.*?)\)")

jobs = {}
for fn in sorted(glob.glob(os.path.join(ROOT, "B*.tsv"))):
    for l in open(fn, encoding="utf-8"):
        f = l.rstrip("\n").split("\t")
        if len(f) >= 4:
            jobs[f[0]] = (f[2], f[3])
exits = {}
for l in open(os.path.join(OUT, "_exits.tsv"), encoding="utf-8"):
    f = l.rstrip("\n").split("\t")
    exits[f[0]] = (int(f[1]), int(f[2]), f[3] if len(f) > 3 else "")


def audit(jid):
    p = os.path.join(OUT, jid + ".fa.log")
    calls, skip = [], collections.Counter()
    if os.path.exists(p):
        for l in open(p, encoding="utf-8", errors="replace"):
            m = line.match(l)
            if m:
                calls.append((m.group(1), float(m.group(3)), float(m.group(4)), m.group(5)))
                continue
            m = na.match(l)
            if m:
                skip[m.group(3)[:30]] += 1
    return calls, skip


# quoted digits: the longest decimal on the lines of the notes that name the script (and three lines after)
rank = json.load(open(os.path.join(ROOT, "rank.json")))
byname = {os.path.basename(r[0]): r for r in rank}
docs = {}
for root in ("notes", "proof", "paper", "hp", "solver"):
    for dp, dn, fn in os.walk(os.path.join(REPO, root)):
        for x in fn:
            if x.endswith(".md"):
                docs[os.path.join(dp, x)] = open(os.path.join(dp, x), encoding="utf-8", errors="replace").read().splitlines()
for x in ("GAMMA.md", "PROOF.md", "ALGORITHM.md", "README.md"):
    docs[os.path.join(REPO, x)] = open(os.path.join(REPO, x), encoding="utf-8", errors="replace").read().splitlines()
dec = re.compile(r"(?<![\w.])[-+]?(\d+)\.(\d+)(?![\w.])")


def quoted(name):
    pb = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(name) + r"(?![A-Za-z0-9_])")
    best, nums, where = 0, 0, ""
    for d, L in docs.items():
        for i, l in enumerate(L):
            if pb.search(l):
                for m in dec.finditer(" ".join(L[i:i + 4])):
                    digs = (m.group(1) + m.group(2)).lstrip("0")
                    nums += 1
                    if len(digs) > best and len(digs) <= 17:
                        best, where = len(digs), os.path.relpath(d, REPO).replace("\\", "/") + f":{i + 1}"
    return best, nums, where


def swap(jid):
    pa, pb = os.path.join(OUT, jid + ".out"), os.path.join(OUT, jid + "__swap.out")
    if not (os.path.exists(pa) and os.path.exists(pb)):
        return None
    num = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?")
    skipre = re.compile(r"\d+(?:\.\d+)? ?s\]|\(\d+(?:\.\d+)? s\)|\bin \d+(?:\.\d+)? s|seconds|elapsed|\bsec\b|wall|time[: ]|\bs total\b|\d+ s\b", re.I)
    A = open(pa, encoding="utf-8", errors="replace").read().splitlines()
    B = open(pb, encoding="utf-8", errors="replace").read().splitlines()
    worst, ex, structural, nd = 0.0, "", abs(len(A) - len(B)), 0
    for a, b in zip(A, B):
        if a == b:
            continue
        ta, tb = num.findall(a), num.findall(b)
        if len(ta) != len(tb) or num.sub("#", a) != num.sub("#", b):
            structural += 1
            continue
        if skipre.search(a):
            continue
        lw = 0.0
        for x, y in zip(ta, tb):
            if x != y:
                try:
                    fx, fy = float(x), float(y)
                except ValueError:
                    continue
                lw = max(lw, abs(fx - fy) / max(abs(fx), abs(fy), 1e-300))
        if lw > 0:
            nd += 1
            if lw > worst:
                worst, ex = lw, a.strip()[:100]
    return worst, nd, structural, ex


def verdict(noise, qd):
    if qd <= 0:
        return "?"
    u = 10.0 ** -qd
    return "OK" if noise < u / 10 else ("WATCH" if noise < u else "BAD")


rows = []
for jid, (cwd, cmd) in jobs.items():
    if jid.endswith("__swap") or jid not in exits:
        continue
    calls, skip = audit(jid)
    script = os.path.basename(cmd.split()[0])
    if cmd.startswith("../"):
        script = os.path.basename(cmd.split()[0])
    q, nq, qw = quoted(script)
    row = dict(job=jid, script=(cwd + "/" + cmd.split()[0]).replace("./", "").replace("/../", "/"), cmd=cmd, exit=exits[jid][0], secs=exits[jid][1], capped=exits[jid][2],
               calls=len(calls), sites=len({c[3] for c in calls}), skip=sum(skip.values()), qd=q, qnums=nq, qwhere=qw)
    if calls:
        conds = [c[1] for c in calls]
        errs = [c[2] for c in calls]
        tail = calls[-max(1, len(calls) // 20):]
        row.update(cond=max(conds), noise=max(conds) * U, err=max(errs), med=statistics.median(conds), tailcond=max(c[1] for c in tail),
                   tailerr=max(c[2] for c in tail), at=max(calls, key=lambda c: c[1])[3], aterr=max(calls, key=lambda c: c[2])[3])
        row["v_bound"] = verdict(row["noise"], q)
        row["v_meas"] = verdict(row["err"], q)
    sw = swap(jid)
    row["swap"] = sw
    rows.append(row)
json.dump(rows, open(os.path.join(ROOT, "table.json"), "w"), indent=0, default=str)
rows.sort(key=lambda r: -r.get("noise", -1))
print(f"{'job':26s} exit  calls  cond(max) noise(c*2^-53) err(max)   qd  bound   meas   swap-change  at")
for r in rows:
    if r["calls"] == 0:
        continue
    sw = r["swap"]
    print(f"{r['job'][:26]:26s} {r['exit']:4d} {r['calls']:6d} {r['cond']:9.2e} {r['noise']:9.2e} {r['err']:9.2e} {r['qd']:3d}  {r['v_bound']:6s} {r['v_meas']:6s} "
          f"{('%9.2e' % sw[0]) if sw else '    -    '}  {r['at']}")
print()
print("no audited call:", ", ".join(f"{r['job']}({r['exit']})" for r in rows if r["calls"] == 0))
