"""summarize.py OUTDIR [OUT.tsv]: per job, the audit's lines reduced: calls, the worst cond, cond * 2^-53, the worst float64 error, and where."""
import collections, os, re, sys

U = 2.0 ** -53
line = re.compile(r"fit_audit: (\w+)\s+(\(.*?\))\s+cond\s+(\S+)\s+float64 vs double-double\s+(\S+)\s+at (\S+)")
na = re.compile(r"fit_audit: (\w+)\s+(\(.*?\)) not audited \((.*?)\)(?: at (\S+))?")
out = sys.argv[1]
exits = {}
ex = os.path.join(out, "_exits.tsv")
if os.path.exists(ex):
    for l in open(ex, encoding="utf-8"):
        f = l.rstrip("\n").split("\t")
        exits[f[0]] = (f[1], f[2], f[3] if len(f) > 3 else "")
rows = []
for fn in sorted(os.listdir(out)):
    if not fn.endswith(".fa.log"):
        continue
    jid = fn[:-7]
    calls = []
    skipped = collections.Counter()
    for l in open(os.path.join(out, fn), encoding="utf-8", errors="replace"):
        m = line.match(l)
        if m:
            calls.append((m.group(1), m.group(2), float(m.group(3)), float(m.group(4)), m.group(5)))
            continue
        m = na.match(l)
        if m:
            skipped[m.group(3)[:40]] += 1
    e = exits.get(jid, ("?", "?", ""))
    if calls:
        wc = max(calls, key=lambda c: c[2])
        we = max(calls, key=lambda c: c[3])
        rows.append((jid, len(calls), len({c[4] for c in calls}), wc[2], wc[2] * U, we[3], wc[4], we[4], wc[0] + wc[1], dict(skipped), e))
    else:
        rows.append((jid, 0, 0, 0.0, 0.0, 0.0, "", "", "", dict(skipped), e))
rows.sort(key=lambda r: -r[4])
head = "job\tcalls\tsites\tworst_cond\tcond_x_2^-53\tworst_err\tat_worst_cond\tat_worst_err\tshape\tnot_audited\texit,secs,capped"
lines = [head]
for r in rows:
    lines.append("\t".join([r[0], str(r[1]), str(r[2]), f"{r[3]:.2e}", f"{r[4]:.2e}", f"{r[5]:.2e}", r[6], r[7], r[8],
                            ";".join(f"{k}:{v}" for k, v in r[9].items()), ",".join(r[10])]))
if len(sys.argv) > 2:
    open(sys.argv[2], "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
for r in rows:
    print(f"{r[0]:24s} calls {r[1]:6d} sites {r[2]:3d}  cond {r[3]:9.2e}  cond*2^-53 {r[4]:9.2e}  err {r[5]:9.2e}  {r[6]:28s} {','.join(r[10])}")
