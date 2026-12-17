# Builds result_table.md from the files of this folder: python3 -I result_table.py (the folder is the script's own).
import gzip, json, os, re, statistics as st, datetime as dt
F = os.path.dirname(os.path.abspath(__file__))
RUNS = ["pre_1", "post_2", "post_3", "pre_4", "pre_5"]
KERNEL = {r: r.split("_")[0] for r in RUNS}
NOTE = {"pre_1": "loaded from 19:08", "post_2": "budget 2.5k at start", "post_3": "", "pre_4": "", "pre_5": "cool start after a stopped warm try"}

def dtp(s): return dt.datetime.strptime(s, "%Y-%m-%d %H:%M:%S")
starts, ends = {}, {}
for l in open(F + "/run_ab.log"):
    m = re.match(r"(\d+-\d+-\d+ \d+:\d+:\d+) (start|end) (\w+)", l)
    if m: (starts if m.group(2) == "start" else ends)[m.group(3)] = dtp(m.group(1))   # the last line of a name wins
tb = []
for l in gzip.open(F + "/thermal_unified_log.txt.gz", "rt"):
    m = re.match(r"(\d+-\d+-\d+ \d+:\d+:\d+)\.\d+ .*Thermal Budget (\d+)$", l)
    if m: tb.append((dtp(m.group(1)) + dt.timedelta(hours=8), int(m.group(2))))   # the unified log prints local time, UTC-8
def tb_at(t):
    c = [v for (x, v) in tb if t - dt.timedelta(seconds=5) <= x <= t]
    return c[-1] if c else None   # none: the kernel stops logging at its cap of 65,000

def run(r):
    d = json.load(open(f"{F}/{r}.json")); log = open(f"{F}/{r}.log").read()
    g = lambda pat: float(re.search(pat, log).group(1))
    x = dict(run=r, kernel=KERNEL[r], call=d["t_call"], jac=d["t_jac"], lu=d["t_lu"], Fb=d["F"], Fa=d["F_after"], real=g(r"([\d.]+) real"),
             user=g(r"([\d.]+) user"), rss=g(r"(\d+)\s+maximum resident") / 1e9, instr=g(r"(\d+)\s+instructions retired"), cyc=g(r"(\d+)\s+cycles elapsed"))
    x["ipc"] = x["instr"] / x["cyc"]
    l1 = []
    for l in open(f"{F}/load_{r}.log"):
        m = re.match(r"\S+ \{ ([\d.]+) ", l)
        if m: l1.append(float(m.group(1)))
    x.update(lmed=st.median(l1), lmean=st.mean(l1), lmax=max(l1), above9=sum(1 for v in l1 if v > 9) / len(l1), nload=len(l1))
    t0, t1 = starts[r], ends[r]; x["t0"] = t0
    x["tb0"], x["tb120"] = tb_at(t0), tb_at(t0 + dt.timedelta(seconds=120))
    v = [b for (t, b) in tb if t0 <= t <= t1]
    x["tbmed"], x["tbmin"] = st.median(v), min(v)
    ma = []
    for l in open(F + "/charge.log"):
        m = re.match(r"(\d+:\d+:\d+) pct \d+ mA (-?\d+)", l)
        if m:
            h, mi, s = map(int, m.group(1).split(":"))
            t = dt.datetime(t0.year, t0.month, t0.day) + dt.timedelta(hours=h, minutes=mi, seconds=s)
            if t < t0 - dt.timedelta(hours=12): t += dt.timedelta(days=1)
            if t < t0: t += dt.timedelta(days=1) if (t0 - t).total_seconds() > 43200 else dt.timedelta(0)
            if t0 <= t <= t1: ma.append(int(m.group(2)))
    x["ma"] = st.mean(ma) if ma else None
    return x
R = {r: run(r) for r in RUNS}
pct = lambda a, b: 100.0 * (b - a) / a
mean = lambda rs, k: st.mean(R[r][k] for r in rs)
out = []
w = out.append
w("# Result table (made by result_table.py from the files of this folder)\n")
w("Kernel pre = c898bc3b, post = 37da2258. One tilted Newton step on W37, 6 threads, `--match out --plan stored`. TB = the kernel's Thermal Budget (unit not verified), read back from the unified log (`thermal_unified_log.txt.gz`); GHz = cycles elapsed over user CPU seconds (the mean clock of the cores that ran the threads); `cap` = the kernel logged none in the 5 s before, i.e. at its 65,000 cap.\n")
w("| run | start UTC | call s | Jacobian s | LU s | user s | instr | cycles | IPC | GHz | load med | load mean | load max | share >9 | TB +0 s | TB +120 s | TB median in run | mA | note |")
w("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in RUNS:
    x = R[r]
    f = lambda v: "cap" if v is None else f"{v:,}"
    w(f"| {r} | {x['t0']:%m-%d %H:%M} | {x['call']:,.1f} | {x['jac']:,.1f} | {x['lu']:.1f} | {x['user']:,.0f} | {x['instr']:.4g} | {x['cyc']:.4g} | {x['ipc']:.3f} | {x['cyc']/x['user']/1e9:.3f} | {x['lmed']:.2f} | {x['lmean']:.2f} | {x['lmax']:.1f} | {100*x['above9']:.0f}% | {f(x['tb0'])} | {f(x['tb120'])} | {x['tbmed']:,.0f} | {x['ma']:+.0f} | {NOTE[r]} |")
w("")
w("| run | max resident GB | F before | F after |")
w("|---|---|---|---|")
for r in RUNS: w(f"| {r} | {R[r]['rss']:.2f} | {R[r]['Fb']:.4g} | {R[r]['Fa']:.4g} |")
w("")
sets = {"pre, all three runs (pre_1, pre_4, pre_5)": ["pre_1", "pre_4", "pre_5"], "pre, pre_1 set aside (pre_4, pre_5)": ["pre_4", "pre_5"]}
post = ["post_2", "post_3"]
w("Kernel means, post minus pre as a signed percent of pre (mean of each kernel's runs):\n")
w("| pre set | pre call s | post call s | call | instructions | cycles | IPC |")
w("|---|---|---|---|---|---|---|")
verdicts = {}
for name, ps in sets.items():
    pc, qc = mean(ps, "call"), mean(post, "call")
    ipc_p, ipc_q = mean(ps, "instr") / mean(ps, "cyc"), mean(post, "instr") / mean(post, "cyc")
    w(f"| {name} | {pc:,.1f} | {qc:,.1f} | {pct(pc, qc):+.1f}% | {pct(mean(ps,'instr'), mean(post,'instr')):+.1f}% | {pct(mean(ps,'cyc'), mean(post,'cyc')):+.1f}% | {pct(ipc_p, ipc_q):+.1f}% |")
    spread = lambda rs: 100 * (max(R[r]['call'] for r in rs) - min(R[r]['call'] for r in rs)) / mean(rs, "call")
    gap = min(R[q]["call"] for q in post) / max(R[p]["call"] for p in ps)
    conf = gap >= 1.20 and spread(ps) <= 10 and spread(post) <= 10
    refu = abs(pct(pc, qc)) <= 5
    verdicts[name] = ("confirmed" if conf else "refuted" if refu else "inconclusive", pct(pc, qc), 100 * (gap - 1), spread(ps), spread(post))
w("")
w("Reading rule from forecast.md (fixed before the first run): confirmed if both post calls exceed both pre calls by at least 20% and the same-kernel runs agree within 10%; refuted if the means differ by 5% or less; otherwise inconclusive.\n")
w("| pre set | smallest post call over largest pre call | spread of pre calls (max-min over mean) | spread of post calls | means differ by | verdict |")
w("|---|---|---|---|---|---|")
for name, (v, d, g, sp, sq) in verdicts.items(): w(f"| {name} | {g:+.1f}% | {sp:.1f}% | {sq:.1f}% | {d:+.1f}% | {v} |")
w("")
order = sorted(RUNS, key=lambda r: R[r]["call"])
w("Calls in order, fastest first: " + ", ".join(f"{r} {R[r]['call']:,.1f}" for r in order) + ".\n")
w("Compares (`bench_step.py compare`, each with its one-ulp control):\n")
for fn in ("compare_pre.log", "compare_post.log", "compare_pre_post.log", "compare_pre145.log"):
    t = open(F + "/" + fn).read().strip().splitlines()
    w(f"- `{fn}`: " + "; ".join(re.sub(r"/Users/\S*/ab_37da2258/", "", l) for l in t))
w("")
bl = {}
for k in ("pre", "post"):
    log = open(f"{F}/build_{k}.log").read()
    real = float(re.search(r"([\d.]+) real", log).group(1))
    rss = max(int(l.split()[1]) for l in open(f"{F}/build_{k}_rss.log") if len(l.split()) >= 3 and l.split()[1].isdigit()) / 1e6
    bl[k] = (real, rss)
w("Builds: " + "; ".join(f"{k} {v[0]/60:.1f} min, peak sampled tree RSS {v[1]:.2f} GB" for k, v in bl.items()) + ".")
open(F + "/result_table.md", "w").write("\n".join(out) + "\n")
print("\n".join(out))
