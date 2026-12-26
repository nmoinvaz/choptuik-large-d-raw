import glob, math, re, os
os.chdir(os.path.expanduser("~/Source/out-1326n9/raw/I1326-ninth-mm5/newton"))
R = {}
for f in glob.glob("low/w9/s9_D*_J*.txt") + glob.glob("nodes/s9*/s9_D*.txt") + glob.glob("mtest9/D*/s9_*.txt"):
    D = re.search(r"_D([0-9.]+|inf)_", f)[1]
    if D == "inf" or not 45 <= float(D) <= 105: continue
    with open(f) as h: t = h.read(4000).split()
    R[float(D), int(t[0]), int(t[1]), f.split("/")[0]] = 2 * math.pi / float(t[3])
for k in sorted(R):
    print(*k, f"{R[k]:.10f}")
