# Builds bench_table.md from the files of this folder: python3 -I bench_table.py (the folder is the script's own).
# t5's m425/m427 bars: (1) validity, each form's two calls within 2%; (2) merge bar on L against Lf, mean(L) <= 0.97 mean(Lf);
# (3) stop bar after Lf_3; (4) bits; (5) L against P reported, not judged.
import glob, gzip, json, os, re, statistics as st, datetime as dt
F = os.path.dirname(os.path.abspath(__file__))
ORDER = ["L_1", "P_2", "Lf_3", "Lf_4", "P_5", "L_6"]
FORM = lambda r: r.split("_")[0]
LP = "lean plus every crate and hp change since c898bc3b"

def dtp(s): return dt.datetime.strptime(s, "%Y-%m-%d %H:%M:%S")
starts, ends = {}, {}
for l in open(F + "/run_bench.log"):
    m = re.match(r"(\d+-\d+-\d+ \d+:\d+:\d+) (start|end) (\w+)", l)
    if m: (starts if m.group(2) == "start" else ends)[m.group(3)] = dtp(m.group(1))
RUNS = [r for r in ORDER if r in ends and os.path.exists(f"{F}/{r}.json")]
tb = {}
for fn in sorted(glob.glob(F + "/thermal_*.txt.gz")):
    for l in gzip.open(fn, "rt"):
        m = re.match(r"(\d+-\d+-\d+ \d+:\d+:\d+)\.\d+ .*Thermal Budget (\d+)$", l)
        if m: tb[dtp(m.group(1)) + dt.timedelta(hours=8)] = int(m.group(2))   # the unified log prints local time, UTC-8
tb = sorted(tb.items())
def tb_at(t):
    c = [v for (x, v) in tb if t - dt.timedelta(seconds=5) <= x <= t]
    return c[-1] if c else None   # none: the kernel stops logging at its cap of 65,000

def run(r):
    d = json.load(open(f"{F}/{r}.json")); log = open(f"{F}/{r}.log").read()
    g = lambda pat: float(re.search(pat, log).group(1))
    x = dict(run=r, form=FORM(r), call=d["t_call"], jac=d["t_jac"], lu=d["t_lu"], Fb=d["F"], Fa=d["F_after"], cols=d.get("cols", ""), commit=d.get("commit", ""),
             real=g(r"([\d.]+) real"), user=g(r"([\d.]+) user"), rss=g(r"(\d+)\s+maximum resident") / 1e9,
             instr=g(r"(\d+)\s+instructions retired"), cyc=g(r"(\d+)\s+cycles elapsed"))
    x["ipc"] = x["instr"] / x["cyc"]
    l1 = []
    for l in open(f"{F}/load_{r}.log"):
        m = re.match(r"\S+ \{ ([\d.]+) ", l)
        if m: l1.append(float(m.group(1)))
    x.update(lmed=st.median(l1), lmean=st.mean(l1), lmax=max(l1), above9=sum(1 for v in l1 if v > 9) / len(l1))
    t0, t1 = starts[r], ends[r]; x["t0"] = t0
    x["tb0"], x["tb120"] = tb_at(t0), tb_at(t0 + dt.timedelta(seconds=120))
    v = [b for (t, b) in tb if t0 <= t <= t1]
    x["tbmed"], x["tbmin"] = (st.median(v), min(v)) if v else (None, None)
    ma = []
    for l in open(F + "/charge.log"):
        m = re.match(r"(\d+:\d+:\d+) pct \d+ mA (-?\d+)", l)
        if m:
            h, mi, s = map(int, m.group(1).split(":"))
            t = dt.datetime(t0.year, t0.month, t0.day) + dt.timedelta(hours=h, minutes=mi, seconds=s)
            if (t0 - t).total_seconds() > 43200: t += dt.timedelta(days=1)
            if t0 <= t <= t1: ma.append(int(m.group(2)))
    x["ma"] = st.mean(ma) if ma else None
    return x
R = {r: run(r) for r in RUNS}
pct = lambda a, b: 100.0 * (b - a) / a
rs_of = lambda f: [r for r in RUNS if FORM(r) == f]
mean = lambda rs, k: st.mean(R[r][k] for r in rs)
out = []
w = out.append
w("# Result table (made by bench_table.py from the files of this folder)\n")
w(f"L = PR #1297's head bfc3be1e (lean); Lf = the L build with `HP_COLS_FORM=fieldtilt` (main's dispatch, 37da2258's form); P = c898bc3b. "
  f"L against P is {LP}, and is reported, not judged (t5's m427). One tilted Newton step on W37, 6 threads, `--match out --plan stored`. "
  "TB = the kernel's Thermal Budget (unit not verified), read back from the unified log; \"cap\" is 65,000, where the kernel stops logging.\n")
w("| run | start UTC | call s | Jacobian s | LU s | user s | instr | cycles | IPC | GHz | load med | load mean | load max | share >9 | TB +0 s | TB +120 s | TB median in run | mA |")
w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
f_tb = lambda v: "n/a" if v is None else f"{v:,}"
f_tb0 = lambda v: "cap" if v is None else f"{v:,}"
for r in RUNS:
    x = R[r]
    w(f"| {r} | {x['t0']:%m-%d %H:%M} | {x['call']:,.1f} | {x['jac']:,.1f} | {x['lu']:.1f} | {x['user']:,.0f} | {x['instr']:.4g} | {x['cyc']:.4g} | {x['ipc']:.3f} | "
      f"{x['cyc']/x['user']/1e9:.3f} | {x['lmed']:.2f} | {x['lmean']:.2f} | {x['lmax']:.1f} | {100*x['above9']:.0f}% | {f_tb0(x['tb0'])} | {f_tb0(x['tb120'])} | "
      f"{f_tb(x['tbmed'])} | {'n/a' if x['ma'] is None else f'{x['ma']:+.0f}'} |")
w("")
w("| run | max resident GB | F before | F after | commit recorded | HP_COLS_FORM recorded |")
w("|---|---|---|---|---|---|")
for r in RUNS: w(f"| {r} | {R[r]['rss']:.2f} | {R[r]['Fb']:.4g} | {R[r]['Fa']:.4g} | {R[r]['commit']} | '{R[r]['cols']}' |")
w("")
forms = [f for f in ("L", "Lf", "P") if len(rs_of(f)) == 2]
w("Each form's pair, validity bar (1): the two calls within 2% of each other.\n")
w("| form | calls s | (max - min) / mean | max / min - 1 | within 2% | cycles (max - min) / mean | instructions (max - min) / mean |")
w("|---|---|---|---|---|---|---|")
valid = {}
for f in forms:
    a, b = (R[r]["call"] for r in rs_of(f))
    s1, s2 = 100 * abs(a - b) / ((a + b) / 2), 100 * (max(a, b) / min(a, b) - 1)
    valid[f] = max(s1, s2) <= 2.0
    sp_ = lambda k: 100 * abs(R[rs_of(f)[0]][k] - R[rs_of(f)[1]][k]) / ((R[rs_of(f)[0]][k] + R[rs_of(f)[1]][k]) / 2)
    w(f"| {f} | {a:,.1f}, {b:,.1f} | {s1:.2f}% | {s2:.2f}% | {'yes' if valid[f] else 'NO'} | {sp_('cyc'):.2f}% | {sp_('instr'):.3f}% |")
w("")
M = {f: mean(rs_of(f), "call") for f in forms}
w("Form means and signed percent of time (the second over the first, minus one):\n")
w("| form | mean call s | mean Jacobian s | instr | cycles | IPC |")
w("|---|---|---|---|---|---|")
for f in forms:
    w(f"| {f} | {M[f]:,.1f} | {mean(rs_of(f), 'jac'):,.1f} | {mean(rs_of(f), 'instr'):.4g} | {mean(rs_of(f), 'cyc'):.4g} | {mean(rs_of(f), 'instr')/mean(rs_of(f), 'cyc'):.3f} |")
w("")
def row(a, b, label):
    if a in M and b in M:
        ia, ib = mean(rs_of(a), "instr"), mean(rs_of(b), "instr")
        ca, cb = mean(rs_of(a), "cyc"), mean(rs_of(b), "cyc")
        w(f"| {label} | {pct(M[b], M[a]):+.1f}% | {pct(ib, ia):+.1f}% | {pct(cb, ca):+.1f}% | {pct(ib/cb, ia/ca):+.1f}% |")
w("| mean ratio, minus one | time | instructions | cycles | IPC |")
w("|---|---|---|---|---|")
row("L", "Lf", "mean(L)/mean(Lf) - 1 (the lean change alone, one binary)")
row("L", "P", f"mean(L)/mean(P) - 1 ({LP}; reported, not judged)")
row("Lf", "P", "mean(Lf)/mean(P) - 1 (the crates and hp changes with 37da2258's column form)")
w("")
verdict = "unknown"
if all(f in M for f in ("L", "Lf")):
    q = M["L"] / M["Lf"]
    if not (valid.get("L") and valid.get("Lf")): verdict = "INCONCLUSIVE (validity bar (1) fails for " + " and ".join(f for f in ("L", "Lf", "P") if f in valid and not valid[f]) + ")"
    elif q <= 0.97: verdict = "MERGE BAR MET (mean(L) <= 0.97 x mean(Lf))"
    elif q > 1.0: verdict = "NO MERGE (mean(L) above mean(Lf))"
    else: verdict = "INCONCLUSIVE (between -3.0% and 0, t5 decides)"
    w(f"Bar (2) on L against Lf: mean(L)/mean(Lf) = {q:.4f} ({pct(1, q):+.1f}%). Verdict: **{verdict}**.\n")
if all(f in M for f in ("L", "Lf")):
    sp = {f: abs(R[rs_of(f)[0]]["call"] - R[rs_of(f)[1]]["call"]) for f in ("L", "Lf")}
    d = M["L"] - M["Lf"]
    w("Observations (t5's m461, not a verdict): the difference of the means and its ratio to each pair's spread.\n")
    w(f"- mean(L) - mean(Lf) = {d:+,.1f} s ({pct(M['Lf'], M['L']):+.1f}% of mean(Lf)).")
    w(f"- Lf spread |Lf_3 - Lf_4| = {sp['Lf']:,.1f} s ({100*sp['Lf']/M['Lf']:.2f}% of mean(Lf)); |difference of means| / Lf spread = {abs(d)/sp['Lf']:.1f}.")
    w(f"- L spread |L_1 - L_6| = {sp['L']:,.1f} s ({100*sp['L']/M['L']:.2f}% of mean(L)); |difference of means| / L spread = {abs(d)/sp['L']:.1f}.")
    if "P" in M:
        sP = abs(R[rs_of("P")[0]]["call"] - R[rs_of("P")[1]]["call"])
        w(f"- P spread |P_2 - P_5| = {sP:,.1f} s ({100*sP/M['P']:.2f}% of mean(P)), on the same bits and the same instruction count; |difference of means| / P spread = {abs(d)/sP:.1f}.")
    w("- Run order was L_1, P_2, Lf_3, Lf_4, P_5, L_6, so Lf held the two middle slots; the design does not separate a form effect from a time-of-day effect.\n")
if "P" in valid and not valid["P"]: w("Validity of the P pair fails: the L-against-P line has no weight either way.\n")
if "L_1" in R and "Lf_3" in R:
    w(f"Stop bar (3): L_1 / Lf_3 = {R['L_1']['call']/R['Lf_3']['call']:.4f} (stops above 1.10).\n")
w("Compares, bar (4) (`bench_step.py compare`, each with its one-ulp control):\n")
for fn in ("compare_L1_Lf3.log", "compare_L.log", "compare_Lf.log", "compare_P.log", "compare_L1_P2.log", "compare_P2_AB_pre1.log", "compare_L1_AB_post2.log"):
    if os.path.exists(F + "/" + fn):
        t = open(F + "/" + fn).read().strip().splitlines()
        w(f"- `{fn}`: " + "; ".join(re.sub(r"/Users/\S*/(I129\d-macm3/[^:\s]*)", r"\1", l) for l in t))
w("")
bl = []
log = open(f"{F}/build_lean.log").read()
real = float(re.search(r"([\d.]+) real", log).group(1))
rss = max(int(l.split()[1]) for l in open(f"{F}/build_lean_rss.log") if len(l.split()) >= 3 and l.split()[1].isdigit()) / 1e6
w(f"Build of L: {real/60:.1f} min, peak sampled tree RSS {rss:.2f} GB.")
open(F + "/bench_table.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
