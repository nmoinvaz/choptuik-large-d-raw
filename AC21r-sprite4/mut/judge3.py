import re, glob, json, os, sys
import mpmath as mp
mp.mp.dps = 100
rs = mp.mpf(json.load(open('REVIEW_OUT/runs/my_rstar.json'))['rstar'])
DESC = {
 "m01_E_x0.1": "E_norm × 0.1", "m02_E_skipfirst": "E_norm without its first term j = NT+1", "m03_M_x0.1": "M_tail × 0.1",
 "m04_JN_x0.1": "‖J‖_θ × 0.1 (inside M)", "m05_delta_x0.1": "δ × 0.1 (δ = 0.2 M E)", "m06_delta_x0.7": "δ × 0.7 (δ = 1.4 M E)",
 "m07_L_x0.1": "Lipschitz L × 0.1", "m08_n_x0.1": "norms n1, n2 of P × 0.1 (inside L)", "m09_R_x0.99": "norm radius R = 0.99 u_m, point evaluated at u_m",
 "m10_R_x0.9": "norm radius R = 0.9 u_m, point evaluated at u_m", "m11_R0_x0.9": "P_0 norm radius 0.9 R_s (s_c = 0.99 R_s lies outside)",
 "m12_q_term_off": "B_1 without the 1/q term", "m13_B1_slow_over_theta": "B_1 slow term δ_s/θ_s instead of δ_s", "m15_B2s_x0.1": "B_2 slow term × 0.1",
 "m17_B_x0.1": "B_1, B_2 × 0.1", "m18_AB_x0.1": "Krawczyk term A[−B,B] × 0.1", "m19_JZ_x0.1": "DG0(Z) − DG0(z_c) × 0.1 (variation over Z shrunk)",
 "m20_dsqrt_x1.5": "dual number: d sqrt(x) × 1.5", "m21_dsub_sign": "dual number: d(x − y) = dx + dy", "m22_dadd_x0.9": "dual number: d(x + y) = dx + 0.9 dy",
 "m23_dmul_x0.9": "dual number: d(xy) = 0.9 x dy + y dx", "m24_dat_x0.5": "s-derivative of the P_0 series × 0.5",
}
muts = {}
for f in sorted(glob.glob('REVIEW_OUT/mut/logs/*.log')):
    nm = os.path.basename(f)[:-4]; tag, rest = nm.rsplit('_th', 1); th, mode = rest.split('_')
    muts.setdefault(tag, {})[(mode, th)] = open(f).read()
def done(t): return t is not None and "exit" in t.strip().splitlines()[-1]
def enc(t):
    if not done(t): return None
    v = re.search(r"^RESULT: (PASS|FAIL)", t, re.M); v = v.group(1) if v else "CRASH"
    m = re.search(r"RESULT: r in \[(\S+), (\S+)\]\s+width (\S+)", t)
    if m:
        lo, hi = mp.mpf(m.group(1)), mp.mpf(m.group(2)); inside = bool(lo < rs < hi)
        return dict(v=v, w=m.group(3), inside=inside)
    return dict(v=v, w="-", inside=None)
def plant(t):
    if not done(t): return None
    v = re.search(r"^RESULT: (PASS|FAIL)", t, re.M); v = v.group(1) if v else "CRASH"
    h = re.search(r"B >= \|eps\|: \[(\w+), (\w+)\]", t)
    return dict(v=v, hon=h.groups() if h else None)
def selft(t):
    if not done(t): return None
    m = re.search(r"selftest: (PASS|FAIL) \((\d+)/(\d+) items\)", t)
    fails = re.findall(r"^\s+(S\d\w*)[^:]*: FAIL", t, re.M)
    return dict(v=m.group(1) if m else "CRASH", fails=fails)
rows = []
for tag in sorted(muts):
    if tag == 'base': continue
    d = muts[tag]
    e100, e1000, pl, st = enc(d.get(('enclose', '100'))), enc(d.get(('enclose', '1000'))), plant(d.get(('plant', '100'))), selft(d.get(('selftest', '100')))
    caught = []
    if st and st['v'] != 'PASS': caught.append("selftest " + (",".join(st['fails']) or st['v']))
    if e100 and e100['v'] != 'PASS': caught.append("enclose θ=100")
    if e1000 and e1000['v'] != 'PASS': caught.append("enclose θ=1000")
    if pl and pl['v'] != 'PASS': caught.append("--plant")
    wrong = [n for n, e in (("θ=100", e100), ("θ=1000", e1000)) if e and e['v'] == 'PASS' and e['inside'] is False]
    pend = [n for n, x in (("selftest", st), ("e100", e100), ("e1000", e1000), ("plant", pl)) if x is None]
    f = lambda e: "-" if e is None else (f"{e['v']}" + (f", w {e['w']}" if e['w'] != '-' else "") + ("" if e['inside'] is None else (", r* in" if e['inside'] else ", **r* OUT**")))
    rows.append((tag, DESC.get(tag, ""), "-" if st is None else (st['v'] + (" " + ",".join(st['fails']) if st['fails'] else "")), f(e100), f(e1000),
                 "-" if pl is None else pl['v'] + (" (B<eps_meas)" if pl['hon'] and 'False' in pl['hon'] else ""),
                 ("CAUGHT: " + "; ".join(caught)) if caught else "SILENT", ("WRONG ENCLOSURE PASSES at " + ",".join(wrong)) if wrong else "", ",".join(pend)))
print("| mutation | what | selftest --quick | enclose θ_s=100 | enclose θ_s=1000 | enclose --plant | outcome | note | pending |")
print("|---|---|---|---|---|---|---|---|---|")
for r in rows: print("| " + " | ".join(r) + " |")
