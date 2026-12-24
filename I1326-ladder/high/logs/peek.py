import json, glob, os, sys
for s in sys.argv[1:]:
    ds = sorted({os.path.basename(p)[1:-4].split("_")[0] for p in glob.glob(f"{s}/D*.npz")}, key=float)
    for d in ds:
        r = {}
        for suf in ("_h5", "_h7", ""):
            p = f"{s}/D{d}{suf}.npz.jsonl"
            if os.path.exists(p):
                q = json.loads(open(p).read().splitlines()[-1]); r[q["kf"]] = q
        t = r[max(r)]
        diff = f"{float(r[7]['Delta']) - float(r[5]['Delta']):+.2e}" if 5 in r and 7 in r else ""
        print(f"{s} D {d:6s} kf{max(r)} Delta {float(t['Delta']):.12f} A {t['A']:.7f} h3/h1 {t['h']['3']/t['h']['1']:.4f} kf7-kf5 {diff} |F| {t['F']:.0e} gain {t['gain']:.0e}")
