import re, glob, json, os, sys
import mpmath as mp
mp.mp.dps = 100
rs = mp.mpf(json.load(open('REVIEW_OUT/runs/my_rstar.json'))['rstar'])
muts = {}
for f in sorted(glob.glob('REVIEW_OUT/mut/logs/*.log')):
    nm = os.path.basename(f)[:-4]; tag, rest = nm.rsplit('_th', 1); th, mode = rest.split('_')
    muts.setdefault(tag, {})[(mode, th)] = open(f).read()
def enc(txt):
    if txt is None: return "-"
    if "exit" not in txt.strip().splitlines()[-1]: return "running"
    m = re.search(r"RESULT: r in \[(\S+), (\S+)\]\s+width (\S+)", txt)
    v = re.search(r"^RESULT: (PASS|FAIL)", txt, re.M)
    v = v.group(1) if v else "CRASH"
    if m:
        lo, hi = mp.mpf(m.group(1)), mp.mpf(m.group(2)); inside = lo < rs < hi
        return f"{v}, w={m.group(3)}, r* {'in' if inside else 'OUT'}"
    return f"{v} (no enclosure)"
def plant(txt):
    if txt is None: return "-"
    if "exit" not in txt.strip().splitlines()[-1]: return "running"
    v = re.search(r"^RESULT: (PASS|FAIL)", txt, re.M); v = v.group(1) if v else "CRASH"
    h = re.search(r"B >= \|eps\|: \[(\w+), (\w+)\]", txt)
    z = re.search(r"planted z_0 in the enclosure: (\w+)", txt)
    extra = []
    if h and "False" in h.groups(): extra.append("B<eps")
    if z and z.group(1) == "False": extra.append("z0 out")
    return v + (" (" + ",".join(extra) + ")" if extra else "")
def selft(txt):
    if txt is None: return "-"
    if "exit" not in txt.strip().splitlines()[-1]: return "running"
    m = re.search(r"selftest: (PASS|FAIL) \((\d+)/(\d+) items\)", txt)
    fails = re.findall(r"^\s+(S\d\w*)[^:]*: FAIL", txt, re.M)
    if not m: return "CRASH"
    return m.group(1) + (" " + ",".join(fails) if fails else "")
print("| mutation | selftest --quick | enclose θ_s=100 | enclose θ_s=1000 | enclose --plant |")
print("|---|---|---|---|---|")
for tag in sorted(muts):
    d = muts[tag]
    print(f"| {tag} | {selft(d.get(('selftest','100')))} | {enc(d.get(('enclose','100')))} | {enc(d.get(('enclose','1000')))} | {plant(d.get(('plant','100')))} |")
