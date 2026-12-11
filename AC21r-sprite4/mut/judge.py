import re, glob, json, os, sys
import mpmath as mp
mp.mp.dps = 100
rs = mp.mpf(json.load(open('REVIEW_OUT/runs/my_rstar.json'))['rstar'])
rows = []
def parse_enclose(txt):
    d = {}
    m = re.search(r"RESULT: r in \[(\S+), (\S+)\]\s+width (\S+)", txt)
    if m:
        lo, hi = mp.mpf(m.group(1)), mp.mpf(m.group(2)); d.update(lo=lo, hi=hi, width=m.group(3), contains=bool(lo < rs < hi),
              off=mp.nstr((rs - (lo + hi)/2)/((hi - lo)/2), 4) if hi > lo else "n/a")
    m = re.findall(r"closes (True|False)", txt)
    d['contract'] = m[:2] if m else []
    d['K0'] = bool(re.search(r"K\(Z\): r in .* closes: True", txt))
    m = re.search(r"B >= \|eps\|: \[(\w+), (\w+)\]", txt)
    d['hon'] = (m.group(1), m.group(2)) if m else None
    m = re.search(r"planted z_0 in the enclosure: (\w+)", txt)
    d['plant_in'] = m.group(1) if m else None
    m = re.search(r"^RESULT: (PASS|FAIL)", txt, re.M)
    d['verdict'] = m.group(1) if m else ("crash" if "Traceback" in txt else "?")
    m = re.search(r"Traceback.*\n(?:.*\n)*?(\w+Error.*)", txt)
    d['err'] = m.group(1)[:80] if m else ""
    m = re.search(r"remainder bounds B = \(\[([\d.e+-]+)", txt)
    return d
def parse_selftest(txt):
    fails = re.findall(r"^\s+(S\d\w* [^:]*): FAIL", txt, re.M)
    m = re.search(r"selftest: (PASS|FAIL) \((\d+)/(\d+) items\)", txt)
    return dict(verdict=m.group(1) if m else "?", n=f"{m.group(2)}/{m.group(3)}" if m else "", fails=fails)
out = []
for f in sorted(glob.glob('REVIEW_OUT/mut/logs/*.log')):
    nm = os.path.basename(f)[:-4]
    tag, rest = nm.rsplit('_th', 1)
    th, mode = rest.split('_')
    txt = open(f).read()
    if "exit" not in txt.splitlines()[-1]:
        out.append((tag, th, mode, "RUNNING")); continue
    if mode == "selftest":
        d = parse_selftest(txt)
        out.append((tag, th, mode, f"{d['verdict']} {d['n']}  failing items: {d['fails']}"))
    else:
        d = parse_enclose(txt)
        if 'contains' in d:
            s = f"{d['verdict']}: width {d['width']}, contains my r*: {d['contains']}, (r*-mid)/halfwidth {d['off']}"
        else:
            s = f"{d['verdict']} (no enclosure) contraction closes {d['contract']} K closes {d['K0']} {d['err']}"
        if mode == "plant": s += f"; B>=|eps_meas| {d['hon']}; planted z_0 inside {d['plant_in']}"
        out.append((tag, th, mode, s))
for r in out: print(f"{r[0]:26s} th={r[1]:>5s} {r[2]:8s} {r[3]}")
