"""logstats.py OUTDIR OUT.tsv: per job and call site of the audit logs: calls, shapes, cond median/p99/max, float64 error median/p99/max, and the
conditions' share above 1e10 (the plain runs only; the swap logs repeat them)."""
import collections, os, re, sys

line = re.compile(r"fit_audit: (\w+)\s+(\(.*?\))\s+cond\s+(\S+)\s+float64 vs double-double\s+(\S+)\s+at (\S+)")
out = sys.argv[1]
rows = []
for fn in sorted(os.listdir(out)):
    if not fn.endswith(".fa.log") or "__swap" in fn:
        continue
    jid = fn[:-7]
    S = collections.defaultdict(lambda: [[], [], set(), ""])
    for l in open(os.path.join(out, fn), encoding="utf-8", errors="replace"):
        m = line.match(l)
        if m:
            s = S[m.group(5)]
            s[0].append(float(m.group(3)))
            s[1].append(float(m.group(4)))
            if len(s[2]) < 4:
                s[2].add(m.group(2))
            s[3] = m.group(1)
    for site, (c, e, shapes, kind) in S.items():
        c.sort()
        e.sort()
        n = len(c)
        q = lambda a, p: a[min(n - 1, int(p * n))]
        rows.append((jid, site, kind, n, ";".join(sorted(shapes)), q(c, 0.5), q(c, 0.99), c[-1], q(e, 0.5), q(e, 0.99), e[-1], sum(x > 1e10 for x in c) / n))
with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as fh:
    fh.write("job\tsite\tkind\tcalls\tshapes(first four)\tcond_median\tcond_p99\tcond_max\terr_median\terr_p99\terr_max\tshare_cond_above_1e10\n")
    for r in rows:
        fh.write("\t".join([r[0], r[1], r[2], str(r[3]), r[4]] + [f"{x:.2e}" for x in r[5:]]) + "\n")
print(len(rows), "job-site rows")
