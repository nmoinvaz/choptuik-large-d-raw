import re, glob, json, os
import mpmath as mp
mp.mp.dps = 100
rs = mp.mpf(json.load(open('REVIEW_OUT/runs/my_rstar.json'))['rstar'])
LOGS = 'SPRITE_OUT/mut/logs'
DESC = {
 "m01_E_x0.1": "E_norm × 0.1", "m02_E_skipfirst": "E_norm without its first term", "m03_M_x0.1": "M_tail × 0.1",
 "m04_JN_x0.1": "‖J‖_θ × 0.1 (in M)", "m05_delta_x0.1": "δ × 0.1", "m06_delta_x0.7": "δ × 0.7",
 "m07_L_x0.1": "L × 0.1", "m08_n_x0.1": "n1, n2 × 0.1 (in L)", "m09_R_x0.99": "R = 0.99 u_m", "m10_R_x0.9": "R = 0.9 u_m",
 "m11_R0_x0.9": "P_0 radius 0.9 R_s", "m12_q_term_off": "B_1 without 1/q term", "m13_B1_slow_over_theta": "B_1 slow term δ_s/θ_s",
 "m15_B2s_x0.1": "B_2 slow term × 0.1", "m17_B_x0.1": "B × 0.1", "m18_AB_x0.1": "Krawczyk A[−B,B] × 0.1",
 "m19_JZ_x0.1": "DG0(Z) − DG0(z_c) × 0.1", "m20_dsqrt_x1.5": "d√x × 1.5", "m21_dsub_sign": "d(x−y) = dx + dy",
 "m22_dadd_x0.9": "d(x+y) = dx + 0.9 dy", "m23_dmul_x0.9": "d(xy) = 0.9 x dy + y dx", "m24_dat_x0.5": "P_0 s-derivative × 0.5",
 "x01_R_x1.002": "R = 1.002 u_m (control: must pass)"}
OLD = {}
for line in open('REVIEW_OUT/mut/matrix.md'):
    c = [x.strip() for x in line.strip().strip('|').split('|')]
    if len(c) >= 8 and re.match(r'm\d\d_', c[0]):
        o, n = c[6], c[7]
        OLD[c[0]] = ("WRONG ENCLOSURE PASSES" if "WRONG" in n else ("SILENT" if o == "SILENT" else "caught by selftest/plant only"))
def label(t):
    if re.search(r"^FAIL: .*outside the disc.*", t, re.M): return "|u|≤R assertion (" + re.search(r"FAIL: (P_[s0])", t).group(1) + ")"
    if "FAIL: the Krawczyk step does not contain a planted zero" in t: return "planted Krawczyk"
    if "FAIL: DG0 (dual" in t: return "Jacobian vs finite differences"
    if "FAIL: M_tail is below" in t: return "M_tail vs ‖(j0 μ−J)⁻¹‖"
    if "FAIL: a contraction does not close" in t: return "contraction (δ radius / κ)"
    if "FAIL: a bound is below the measured truncation error" in t:
        bad = re.findall(r"honesty (P_s|P_0): [^\n]*: False|honesty (G): [^\n]*False", t)
        names = [a or b for a, b in bad]
        return "F6 " + " ".join(x for x in (("tail " + "+".join(n for n in names if n != "G")) if any(n != "G" for n in names) else "", "G" if "G" in names else "") if x)
    return "?"
def cell(t, plant=False):
    if "exit" not in t.strip().splitlines()[-1]: return "pending"
    v = re.search(r"^RESULT: (PASS|FAIL)", t, re.M)
    m = re.search(r"RESULT: r in \[(\S+), (\S+)\]\s+width (\S+)", t)
    if v and v.group(1) == "PASS" and plant:
        return "PASS (z_0 in: " + re.search(r"planted z_0 in the enclosure: (\w+)", t).group(1) + ")"
    if v and v.group(1) == "PASS":
        lo, hi = mp.mpf(m.group(1)), mp.mpf(m.group(2))
        return f"PASS w {m.group(3)}, r* {'in' if lo < rs < hi else '**OUT**'}"
    return "FAIL: " + label(t)
def st(t):
    m = re.search(r"selftest: (PASS|FAIL) \((\d+)/(\d+) items\)", t)
    fails = re.findall(r"^\s+(S\d+\w*)[^:]*: FAIL", t, re.M)
    return "PASS" if m and m.group(1) == "PASS" else "FAIL " + ",".join(fails)
d = {}
for f in sorted(glob.glob(LOGS + '/*.log')):
    nm = os.path.basename(f)[:-4]; tag, rest = nm.rsplit('_th', 1); th, mode = rest.split('_')
    d.setdefault(tag, {})[(mode, th)] = open(f).read()
print("| mutation | what | review (old file) | selftest --quick | enclose θ_s=100 | enclose θ_s=1000 | enclose --plant |")
print("|---|---|---|---|---|---|---|")
for tag in sorted(t for t in d if t != 'base'):
    r = d[tag]
    g = lambda k: r.get(k)
    print(f"| {tag.split('_')[0]} | {DESC.get(tag, tag)} | {OLD.get(tag, '-')} | {st(g(('selftest','100'))) if g(('selftest','100')) else '-'} | "
          f"{cell(g(('enclose','100'))) if g(('enclose','100')) else '-'} | {cell(g(('enclose','1000'))) if g(('enclose','1000')) else '-'} | {cell(g(('plant','100')), True) if g(('plant','100')) else '-'} |")
b = d['base']
print(f"| base | no mutation | - | {st(b[('selftest','100')])} | {cell(b[('enclose','100')])} | {cell(b[('enclose','1000')])} | {cell(b[('plant','100')], True)} |")
