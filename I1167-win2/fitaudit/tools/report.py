"""report.py: the master table. One row per script of the ranking (quoted scripts first, by the numbers they quote), its run(s), the audit,
the swap diff, the quoted digits and the verdict. Writes fitaudit_table.tsv and fitaudit_table.md next to it."""
import collections, glob, json, math, os, re, statistics, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
U = 2.0 ** -53
line = re.compile(r"fit_audit: (\w+)\s+(\(.*?\))\s+cond\s+(\S+)\s+float64 vs double-double\s+(\S+)\s+at (\S+)")
na = re.compile(r"fit_audit: (\w+)\s+(\(.*?\)) not audited \((.*?)\)")
rank = json.load(open(os.path.join(ROOT, "rank.json")))
manual = json.load(open(os.path.join(ROOT, "manual.json"))) if os.path.exists(os.path.join(ROOT, "manual.json")) else {}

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

by_script = collections.defaultdict(list)
for jid, (cwd, cmd) in jobs.items():
    if jid.endswith("__swap") or jid not in exits:
        continue
    by_script[os.path.basename(cmd.split()[0])].append(jid)


def audit(jid):
    p = os.path.join(OUT, jid + ".fa.log")
    calls, skip = [], collections.Counter()
    if os.path.exists(p):
        for l in open(p, encoding="utf-8", errors="replace"):
            m = line.match(l)
            if m:
                calls.append((m.group(1), m.group(2), float(m.group(3)), float(m.group(4)), m.group(5)))
                continue
            m = na.match(l)
            if m:
                skip[m.group(3)[:30]] += 1
    return calls, skip


num = re.compile(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?")
skipre = re.compile(r"\d+(?:\.\d+)? ?s\]|\(\d+(?:\.\d+)? s\)|\bin \d+(?:\.\d+)? s|seconds|elapsed|\bsec\b|wall|time[: ]|\bs total\b|\d+ s\b", re.I)


def swap(jid, floor=1e-10):
    pa, pb = os.path.join(OUT, jid + ".out"), os.path.join(OUT, jid + "__swap.out")
    if not (os.path.exists(pa) and os.path.exists(pb)):
        return None
    A = open(pa, encoding="utf-8", errors="replace").read().splitlines()
    B = open(pb, encoding="utf-8", errors="replace").read().splitlines()
    best, ex, nd, struct = math.inf, "", 0, abs(len(A) - len(B))
    for a, b in zip(A, B):
        if a == b:
            continue
        ta, tb = num.findall(a), num.findall(b)
        if len(ta) != len(tb) or num.sub("#", a) != num.sub("#", b):
            struct += 1
            continue
        if skipre.search(a):
            continue
        hit = False
        for x, y in zip(ta, tb):
            if x == y:
                continue
            try:
                fx, fy = float(x), float(y)
            except ValueError:
                continue
            if max(abs(fx), abs(fy)) < floor:
                continue
            r = abs(fx - fy) / max(abs(fx), abs(fy))
            agree = -math.log10(r) if r > 0 else 99
            hit = True
            if agree < best:
                best, ex = agree, f"{x} -> {y}   in: " + a.strip()[:90]
        nd += hit
    return dict(agree=(None if best == math.inf else best), lines=nd, struct=struct, ex=ex)


def last_line(jid):
    p = os.path.join(OUT, jid + ".out")
    if not os.path.exists(p):
        return ""
    L = [l for l in open(p, encoding="utf-8", errors="replace").read().splitlines() if l.strip()]
    return L[-1].strip()[:110] if L else ""


rows = []
for f, n, lines, nums, where in rank:
    b = os.path.basename(f)
    r = dict(script=f, nums=nums, lines=lines, quoted_in=", ".join(f"{k}:{v}" for k, v in list(where.items())[:3]))
    js = by_script.get(b, [])
    best = None
    for jid in js:
        calls, skip = audit(jid)
        if calls and (best is None or max(c[2] for c in calls) > best["cond"]):
            conds = [c[2] for c in calls]
            best = dict(job=jid, cmd=jobs[jid][1], cwd=jobs[jid][0], exit=exits[jid][0], capped=exits[jid][2], calls=len(calls),
                        sites=len({c[4] for c in calls}), cond=max(conds), noise=max(conds) * U, err=max(c[3] for c in calls),
                        at=max(calls, key=lambda c: c[2])[4], kinds=",".join(sorted({c[0] for c in calls})), skipped=sum(skip.values()))
    if best:
        r.update(status="measured", **best)
        r["swap"] = swap(best["job"])
    elif js:
        j = next((x for x in js if exits[x][0] == 0), js[-1])
        r.update(status="run, no audited call", job=j, cmd=jobs[j][1], cwd=jobs[j][0], exit=exits[j][0], capped=exits[j][2], calls=0, why=last_line(j))
    else:
        r.update(status="not run", why="")
    m = manual.get(b)
    if m:
        r["manual"] = m
    rows.append(r)
json.dump(rows, open(os.path.join(ROOT, "report.json"), "w"), indent=0, default=str)
st = collections.Counter(r["status"] for r in rows)
print(dict(st))
for r in rows[:70]:
    if r["status"] == "measured":
        sw = r["swap"]
        s = "" if not sw else (f"swap: {sw['lines']} lines, first changed digit {sw['agree']:.1f}" if sw["agree"] else "swap: unchanged")
        print(f"{r['script'][:44]:44s} nums {r['nums']:4d} calls {r['calls']:6d} cond {r['cond']:8.1e} c*2^-53 {r['noise']:8.1e} err {r['err']:8.1e} {s}")
    else:
        print(f"{r['script'][:44]:44s} nums {r['nums']:4d} {r['status']}: {r.get('why', '')[:80]}")
