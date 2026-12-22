import re, os, sys
R = os.path.expanduser("~/raw364f/I364-sprite")
def parse(fn):
    t, r = {}, {}
    sec = 0
    for ln in open(fn):
        if "Z_b      r(u*)" in ln: sec = 1; continue
        if "term by term" in ln: sec = 2; continue
        if "Z_b      1/(2u*)" in ln: continue
        if ln.startswith("  (c)"): sec = 0
        m = re.match(r"\s+(0\.\d+)\s+(.*)", ln)
        if not m: continue
        v = m.group(2).replace("|", " ").split()
        if sec == 1 and v[0] not in ("-",):
            r[float(m.group(1))] = dict(r=float(v[0]))
        if sec == 2:
            t[float(m.group(1))] = [float(x) for x in v[:8]]
    return t, r
for name, fn in (("M=1 (reading r)", "levers_M1_withV.log"), ("M=1 (reading inv)", "levers_M1_withV_inv.log"),
                 ("M=3 (reading r)", "levers_M3_r.log"), ("M=3 (reading inv)", "levers_M3_inv.log")):
    t, r = parse(os.path.join(R, fn))
    print("###", name)
    for u in sorted(t):
        a = t[u]
        print(f"| {u} | {a[0]:.2f} | {a[1]:.2f} | {a[2]:.2f} | {a[3]:.2f} | {a[4]:.2f} | {a[7]:.2f} | {a[7] + 6.19:.2f} |")
