import json, re, sys, statistics as st
F = "/Users/nathan/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258"

def hms(s):
    h, m, x = map(int, s.split(":"))
    return h * 3600 + m * 60 + x

def run(r):
    d = json.load(open(f"{F}/{r}.json"))
    log = open(f"{F}/{r}.log").read()
    g = lambda pat: float(re.search(pat, log).group(1))
    row = dict(run=r, call=d["t_call"], jac=d["t_jac"], lu=d["t_lu"], F_before=d["F"], F_after=d["F_after"],
               real=g(r"([\d.]+) real"), user=g(r"([\d.]+) user"), rss_gb=g(r"(\d+)\s+maximum resident") / 1e9,
               instr=g(r"(\d+)\s+instructions retired"), cyc=g(r"(\d+)\s+cycles elapsed"), start=d["start"][-8:])
    rows = []
    for l in open(f"{F}/load_{r}.log"):
        m = re.match(r"(\d+:\d+:\d+) \{ ([\d.]+) .*?(\d+)%", l)
        if m: rows.append((m.group(1), float(m.group(2)), int(m.group(3))))
    l1 = [x[1] for x in rows]
    row.update(load_mean=st.mean(l1), load_med=st.median(l1), load_max=max(l1), pct0=rows[0][2], pct1=rows[-1][2], n=len(rows))
    # window = the run's launch to its end, from run_ab.log (the json's start is after the interpreter's setup)
    ts = {}
    for l in open(f"{F}/run_ab.log"):
        m = re.match(r"\S+ (\d+:\d+:\d+) (start|end) " + r + r"\b", l)
        if m: ts[m.group(2)] = hms(m.group(1))
    t0, t1 = ts["start"], ts["end"]
    if t1 < t0: t1 += 86400   # the run crosses midnight UTC
    wrap = lambda x: x + 86400 if x < t0 and t1 > 86400 else x
    row["window"] = (t0, t1)
    ma = []
    for l in open(f"{F}/charge.log"):
        m = re.match(r"(\d+:\d+:\d+) pct (\d+) mA (-?\d+)", l)
        if m and t0 <= wrap(hms(m.group(1))) <= t1: ma.append(int(m.group(3)))
    row["mA_mean"] = st.mean(ma) if ma else None
    th = []
    for fn in ("thermal.log", "thermal_retro.log"):
        try:
            for l in open(f"{F}/{fn}"):
                m = re.match(r"(\d+:\d+:\d+) Thermal Budget (\d+)", l)
                if m and t0 <= wrap(hms(m.group(1))) <= t1: th.append((wrap(hms(m.group(1))), int(m.group(2))))
        except FileNotFoundError: pass
    th.sort()
    v = [x[1] for x in th]
    row["thermal"] = dict(n=len(v), first=v[0], last=v[-1], median=st.median(v), min=min(v)) if v else None
    row["above9"] = sum(1 for x in l1 if x > 9) / len(l1)
    return row

for r in sys.argv[1:]:
    x = run(r)
    print(f"{x['run']}: start {x['start']} call {x['call']:.1f} jac {x['jac']:.1f} lu {x['lu']:.1f} user {x['user']:.0f} real {x['real']:.1f} "
          f"rss {x['rss_gb']:.2f} GB instr {x['instr']:.4g} cyc {x['cyc']:.4g} IPC {x['instr']/x['cyc']:.3f} F {x['F_before']:.4g}->{x['F_after']:.4g}")
    print(f"   load mean {x['load_mean']:.2f} med {x['load_med']:.2f} max {x['load_max']:.1f} (n {x['n']}); battery {x['pct0']}% -> {x['pct1']}%; "
          f"above-9 share {x['above9']:.2f}; mean battery mA {x['mA_mean']:+.0f}; thermal {x['thermal']}")
