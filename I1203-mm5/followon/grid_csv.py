#!/usr/bin/env python3
"""#1203: every D_m root of the follow-on grid in one CSV, read from the roots' verdict rows, with Ecker et al.'s published gamma.

    python3 -I grid_csv.py RAW_I1203_DIR OUT.csv --ecker=ECKER_CLONE --lowd=PUBLISHED_LOWD_LIMITS.json
                           [--partial] [--mutate=gamma|signchanges|ecker|ecker_commit]

RAW_I1203_DIR is the I1203-mm5 folder. ECKER_CLONE is a read-only clone of github.com/EckerChristian/CriticalSpacetimeCrystal at commit
f002d0af1680abb967e694a121cb2a8de2984b5d (the script reads its text files and .git/HEAD and runs nothing of it). PUBLISHED_LOWD_LIMITS.json
is hp/data/published_lowD_limits.json of the code repository, which records the gamma the paper's text quotes at D 3.05.
Columns: D, Mprime, lam, gamma, lam_change, gamma_change, pivot_ratio, source, ecker_gamma, ecker_diff, ecker_basis, ecker_source.
lam_change and gamma_change are the M' 128 row's value minus the M' 96 row's at the same D (blank on the M' 96 rows): the change from one resolution to
the next by one method, a resolution change and not a bound. Each is recomputed from the cells as written, and the file must agree.
pivot_ratio is the smallest D_m pivot ratio (smallest LU pivot over the largest) over the evaluations of that root's bracket search (the verdict
row's min_pivot_ratio); source is the verdict row's file, relative to the raw repository's root. ecker_diff = gamma - ecker_gamma, blank where
Ecker et al. publish none. Rows: D 3.05 (pilot, M' 96 and 128), then 3.0625, 3.075, 3.1, 3.2, 3.3 (M' 96 and 128 each), where their records exist.
Checks (each can fail; exit 1 and no CSV when one does; a missing file fails unless --partial): the verdict is a bracket_root with one sign change,
gamma = 1/lam to 1e-15, the pivot ratio is above 1e-20, the D in the row is the folder's D and its M' is the file's M'; Ecker's clone is at the
named commit; at D 3.1, 3.2 and 3.3 GammaList.dat and FortranData/dim<D>/512/gam.out give the same gamma, and gam.out's parameter file says 1024
doubled modes (512 modes); the clone holds no gamma below D 3.1 (no GammaList row, no gam.out), so D 3.0625 and 3.075 have none and D 3.05 only the text's.
--mutate=gamma adds 1e-9 to the first gamma read, --mutate=signchanges sets D 3.05's M' 128 count to 2, --mutate=ecker adds 1e-9 to the gam.out
value at D 3.1, --mutate=ecker_commit expects another commit, --mutate=change adds 1e-9 to one written lam_change: each must fail."""
import csv
import glob
import json
import os
import sys

COMMIT = "f002d0af1680abb967e694a121cb2a8de2984b5d"
REPO = "github.com/EckerChristian/CriticalSpacetimeCrystal"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
opt = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
mut = opt.get("mutate")
ROOT, OUT = args[0], args[1]
ECC, LOWD = opt["ecker"], opt["lowd"]
FOLDERS = [(3.05, "pilot"), (3.0625, "D3.0625"), (3.075, "D3.075"), (3.1, "D3.1"), (3.2, "D3.2"), (3.3, "D3.3")]
FILES = [(96, "step2/root_m96.jsonl"), (128, "step3/root_m128.jsonl")]
rows, bad = [], []


def head_commit(clone):
    g = os.path.join(clone, ".git")
    h = open(os.path.join(g, "HEAD")).read().strip()
    if not h.startswith("ref: "):
        return h
    ref = h[5:]
    p = os.path.join(g, ref)
    if os.path.exists(p):
        return open(p).read().strip()
    for ln in open(os.path.join(g, "packed-refs")):
        if ln.strip().endswith(" " + ref):
            return ln.split()[0]
    return None


def ecker_published():
    """D -> (gamma, basis, source) for each grid D; gamma None where none is published."""
    out = {}
    want = COMMIT if mut != "ecker_commit" else "0" * 40
    got = head_commit(ECC)
    if got != want:
        bad.append(f"ecker clone is at {got}, expected {want}")
    gl = {}
    for ln in open(os.path.join(ECC, "complete_data", "GammaList.dat")):
        t = ln.split()
        if len(t) == 2:
            gl[round(float(t[0]), 9)] = float(t[1])
    for D in (3.3, 3.2, 3.1):
        d = os.path.join(ECC, "complete_data", "FortranData", f"dim{D:.4f}", "512")
        g_out = float(open(os.path.join(d, "gam.out")).read().split()[0])
        if mut == "ecker" and D == 3.1:
            g_out += 1e-9
        par = open(os.path.join(d, "shoot_inner.par")).readline().split()
        ny = int(par[0])
        if round(D, 9) not in gl or gl[round(D, 9)] != g_out:
            bad.append(f"ecker D {D}: GammaList {gl.get(round(D, 9))!r} against gam.out {g_out!r}")
        if ny != 1024:
            bad.append(f"ecker D {D}: shoot_inner.par ny {ny}, expected 1024 (512 modes)")
        out[D] = (g_out, "512 modes (ny 1024, doubled modes)",
                  f"{REPO} @ {COMMIT[:7]}: complete_data/GammaList.dat and complete_data/FortranData/dim{D:.4f}/512/gam.out (the two agree)")
    below = [D for D in gl if D < 3.1 - 1e-9] + glob.glob(os.path.join(ECC, "complete_data", "FortranData", "dim3.0*", "*", "gam.out"))
    if below:
        bad.append(f"ecker repository holds gamma below D 3.1: {below[:3]}")
    for D in (3.0625, 3.075):
        out[D] = (None, "none published: no gamma below D 3.1 in the repository (Delta only)",
                  f"{REPO} @ {COMMIT[:7]}: complete_data/GammaList.dat starts at D 3.1; no FortranData/dim3.0*/*/gam.out")
    lo = json.load(open(LOWD))["EEGJ2026_D3.05"]
    if lo["D"] != 3.05 or lo["gamma"] != 0.16:
        bad.append(f"published_lowD_limits.json D 3.05 entry: {lo}")
    out[3.05] = (lo["gamma"], "two digits in the paper's text (rounding +-0.005); not re-read here",
                 "arXiv:2602.10185 Sections 8.2 and 8.3, as recorded in the code repository's hp/data/published_lowD_limits.json key EEGJ2026_D3.05")
    return out


ECK = ecker_published()
for D, folder in FOLDERS:
    for M, rel in FILES:
        p = os.path.join(ROOT, folder, rel)
        if not os.path.exists(p):
            print(f"missing: {folder}/{rel}")
            if "--partial" not in sys.argv:
                bad.append(f"{folder}/{rel}: missing")
            continue
        v = [r for r in map(json.loads, open(p)) if r.get("kind") == "verdict" and r.get("test") == "bracket_root" and r.get("lam") is not None]
        if len(v) != 1:
            bad.append(f"{folder}/{rel}: {len(v)} verdict rows")
            continue
        v = v[0]
        if mut == "gamma" and not rows:                  # the first row read
            v = dict(v, gamma=v["gamma"] + 1e-9)
        if mut == "signchanges" and (D, M) == (3.05, 128):
            v = dict(v, n_signchanges=2)
        why = []
        if v["n_signchanges"] != 1:
            why.append(f"{v['n_signchanges']} sign changes")
        if abs(v["gamma"] - 1 / v["lam"]) > 1e-15:
            why.append(f"|gamma - 1/lam| {abs(v['gamma'] - 1 / v['lam']):.1e}")
        if not v["min_pivot_ratio"] > 1e-20:
            why.append(f"pivot ratio {v['min_pivot_ratio']:.1e}")
        if abs(v["D"] - D) > 1e-12 or v["M"] != M:
            why.append(f"row says D {v['D']} M' {v['M']}")
        if why:
            bad.append(f"{folder}/{rel}: " + ", ".join(why))
        eg, basis, esrc = ECK[D]
        diff = "" if eg is None else repr(v["gamma"] - eg)
        rows.append([D, M, repr(v["lam"]), repr(v["gamma"]), "", "", repr(v["min_pivot_ratio"]), f"I1203-mm5/{folder}/{rel}",
                     "" if eg is None else repr(eg), diff, basis, esrc])
LAM, GAM, LCH, GCH = 2, 3, 4, 5
for r in rows:                                          # the change from M' 96, on the M' 128 row of each D
    r96 = next((q for q in rows if q[0] == r[0] and q[1] == 96), None)
    if r[1] == 128 and r96 is not None:
        r[LCH] = repr(float(r[LAM]) - float(r96[LAM]))
        r[GCH] = repr(float(r[GAM]) - float(r96[GAM]))
if mut == "change":
    k = next((i for i, r in enumerate(rows) if r[LCH] != ""), None)
    if k is not None:
        rows[k][LCH] = repr(float(rows[k][LCH]) + 1e-9)
for r in rows:                                          # recompute from the cells as they will be written
    if r[1] == 128:
        r96 = next((q for q in rows if q[0] == r[0] and q[1] == 96), None)
        if r96 is None:
            continue
        for col, base, name in ((LCH, LAM, "lam_change"), (GCH, GAM, "gamma_change")):
            want = float(r[base]) - float(r96[base])
            if r[col] == "" or abs(float(r[col]) - want) > 1e-15 * max(1.0, abs(float(r[base]))):
                bad.append(f"D {r[0]}: {name} {r[col]!r} against {want!r} from the lam and gamma cells")
for b in bad:
    print("FAIL", b)
if bad:
    print(f"grid_csv{' --mutate=' + mut if mut else ''}: FAIL, no CSV written")
    sys.exit(1)
with open(OUT, "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["D", "Mprime", "lam", "gamma", "lam_change", "gamma_change", "pivot_ratio", "source", "ecker_gamma", "ecker_diff", "ecker_basis", "ecker_source"])
    w.writerows(rows)
print(f"{len(rows)} rows -> {OUT}")
for r in rows:
    print("  " + ", ".join(str(x) for x in r[:10]))
print("mine - Ecker at M' 128 (512-mode gamma where published):")
prev = None
for D in sorted((d for d, _ in FOLDERS), reverse=True):
    r = next((r for r in rows if r[0] == D and r[1] == 128), None)
    if r is None or r[9] == "":
        print(f"  D {D}: none published" if r is not None else f"  D {D}: no M' 128 row")
        continue
    d = float(r[9])
    rel = d / float(r[8])
    note = "" if D != 3.05 else "  (the text's two digits: rounding +-0.005)"
    print(f"  D {D}: {d:+.4e}  relative {rel:+.2e}{note}")
print("M' 128 minus M' 96 (a resolution change by one method, not a bound):")
for D in sorted((d for d, _ in FOLDERS), reverse=True):
    r = next((r for r in rows if r[0] == D and r[1] == 128), None)
    if r is not None and r[LCH] != "":
        print(f"  D {D}: lam {float(r[LCH]):+.3e}  gamma {float(r[GCH]):+.3e}")
print(f"grid_csv{' --mutate=' + mut if mut else ''}: PASS")
