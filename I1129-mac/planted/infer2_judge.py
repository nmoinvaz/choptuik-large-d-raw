"""#1129, step 1 at D 2e4: inference (ii), judged at D 1e3 and 2000 (criteria: ../README.md, "Band 1 at D 2e4 by
inference"). I_hp = 2^-N H, H = ks_band.py's horizon-block change at ks = N against the state's ks (the row ks = N).
PASS iff I_hp >= B_1(2/3) or |log10(I_hp / B_1(2/3))| <= 3, B_1(2/3) from band1_join.py's JSON. Control: 4^-N H must
FAIL by the same test. Reported beside it: H against the state's max |F| at its own ks (H at that level is the residual,
not a band), and w(z_l)^N, the band's growth from z = 1/2 to the state's last node x_l.
    infer2_judge.py KSBAND.json BAND23.json [--json=OUT.json]
Exit 0 iff (ii) passes and its control fails."""
import sys
import json
import math

pos = [x for x in sys.argv[1:] if not x.startswith("--")]
ks, b = json.load(open(pos[0])), json.load(open(pos[1]))
N = ks["N"]
assert b["N"] == N, (b["N"], N)
row = next(r for r in ks["rows"] if r["ks"] == N)
ref = ks["rows"][-1]
lH, lB = math.log10(row["H"]), b["log10_B1"]
lI, lC = lH - N * math.log10(2), lH - N * math.log10(4)
pI, pC = lI >= lB - 3, lC >= lB - 3
zl = ks["xl"] ** 2
lw = N * math.log10((1 - zl) / zl)
print(f"D {ks['D']:g} (N {N}): H {row['H']:.4e} at x_l {ks['xl']} (z {zl:.4f}, w^N 1e{lw:.2f}), ks {N} against {ref['ks']}; "
      f"the state's max |F| at ks {ref['ks']} {ref['maxF']:.3e} (H / max|F| {row['H'] / ref['maxF']:.2e})")
print(f"inference (ii): 2^-N H 1e{lI:.2f} against B_1(2/3) 1e{lB:.2f} ({lI - lB:+.2f} decades): {'PASS' if pI else 'FAIL'}; "
      f"control 4^-N H 1e{lC:.2f} ({lC - lB:+.2f}): {'fails, as required' if not pC else 'PASSES: control did not fire'}")
ok = pI and not pC
jo = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--json=")), "")
if jo:
    json.dump(dict(N=N, H=row["H"], log10_I=lI, log10_C=lC, log10_B23=lB, maxF_ref=ref["maxF"], log10_wN=lw,
                   inference=pI, control_passes=pC, ok=ok), open(jo, "w"), indent=1)
sys.exit(0 if ok else 1)
