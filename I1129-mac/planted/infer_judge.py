"""#1129, step 1 at D 2e4: inference (i) and the checks on its inputs, judged at D 1e3 and 2000 (criteria: ../README.md,
"Band 1 at D 2e4 by inference", as amended at 19:00 UTC with t5's word).
    infer_judge.py --N=499 --tag=TAG [--ref23=REF.json] [--prec=TAG2] [--json=OUT.json] [--mutate=prec]
TAG names the evaluation of one series: band1_TAG_zJ0.667.json, band1_TAG_zJ0.5.json (band1_join.py) and
a0tail_TAG_zJ0.667.json, a0tail_TAG_zJ0.5.json (a0tail.py).
- Validity, per z: the tail bound past K at most 1e-6 of B_1, and A_0's term at N - 1, T(N - 1), at most 1e-6 of B_1;
  a value that fails either is void.
- Precision: --ref23 (D 1e3: the a = 1 641-bit B_1(2/3)) must agree with B_1(2/3) to 1e-6 relative; --prec=TAG2 (D 2000:
  the 213-bit series) must agree with B_1 at both z to 1e-6 relative. --mutate=prec moves the reference by 1e-5
  relative: the precision check must FAIL.
- Inference (i): I = 2^-N B_1(1/2). PASS iff I >= B_1(2/3) or |log10(I / B_1(2/3))| <= 3. Control: 4^-N B_1(1/2) must
  FAIL by the same test.
Exit 0 iff every value is valid, every precision check given passes, (i) passes and its control fails."""
import sys
import json
import math

opt = lambda n, d: next((x.split("=", 1)[1] for x in sys.argv if x.startswith(f"--{n}=")), d)  # noqa: E731
N, tag = int(opt("N", "0")), opt("tag", "")
mut = opt("mutate", "")
dm = math.log10(1 + 1e-5) if mut == "prec" else 0.0
B, T = {}, {}
for z in ("0.667", "0.5"):
    b = json.load(open(f"band1_{tag}_zJ{z}.json"))
    a = json.load(open(f"a0tail_{tag}_zJ{z}.json"))
    assert b["N"] == N == a["N"] and b["plant"] < 0, (b["N"], a["N"], N)
    B[z], T[z] = b, a["log10_T"][N - 1]
ok, out = True, dict(tag=tag, N=N, rows={})
for z in ("0.667", "0.5"):
    lb, lt = B[z]["log10_B1"], B[z]["log10_tail"]
    v_tail, v_a0 = lt - lb <= -6, T[z] - lb <= -6
    ok &= v_tail and v_a0
    out["rows"][z] = dict(log10_B1=lb, log10_tail=lt, log10_T_Nm1=T[z], tail_ok=v_tail, a0_ok=v_a0)
    print(f"{tag} z_J {z}: B_1 1e{lb:.2f}; tail bound 1e{lt:.2f} ({'ok' if v_tail else 'VOID'}); A_0's T(N - 1) "
          f"1e{T[z]:.2f}, {T[z] - lb:+.2f} decades from B_1 ({'ok' if v_a0 else 'VOID: A_0 above 1e-6 of B_1'})")


def rel(l1, l2):
    return abs(10 ** (l1 - l2) - 1)


ref = opt("ref23", "")
if ref:
    r = json.load(open(ref))["log10_B1"] + dm
    e = rel(B["0.667"]["log10_B1"], r)
    ok &= e <= 1e-6
    out["prec_ref23"] = dict(ref=ref, rel=e, ok=e <= 1e-6)
    print(f"precision: B_1(2/3) against {ref} (1e{r:.4f}): relative difference {e:.2e} against 1e-6: "
          f"{'PASS' if e <= 1e-6 else 'FAIL'}")
t2 = opt("prec", "")
if t2:
    for z in ("0.667", "0.5"):
        r = json.load(open(f"band1_{t2}_zJ{z}.json"))["log10_B1"] + dm
        e = rel(B[z]["log10_B1"], r)
        ok &= e <= 1e-6
        out[f"prec_{z}"] = dict(ref=t2, rel=e, ok=e <= 1e-6)
        print(f"precision: B_1({z}) against {t2} (1e{r:.4f}): relative difference {e:.2e} against 1e-6: "
              f"{'PASS' if e <= 1e-6 else 'FAIL'}")
b23, b12 = B["0.667"]["log10_B1"], B["0.5"]["log10_B1"]
lI, lC = b12 - N * math.log10(2), b12 - N * math.log10(4)
pI, pC = lI >= b23 - 3, lC >= b23 - 3
ok &= pI and not pC
out.update(log10_I=lI, log10_C=lC, inference=pI, control_passes=pC, ok=ok)
print(f"inference (i): 2^-N B_1(1/2) 1e{lI:.2f} against B_1(2/3) 1e{b23:.2f} ({lI - b23:+.2f} decades): "
      f"{'PASS' if pI else 'FAIL'}; control 4^-N B_1(1/2) 1e{lC:.2f} ({lC - b23:+.2f}): "
      f"{'fails, as required' if not pC else 'PASSES: control did not fire'}")
print(f"{tag}: {'ALL PASS' if ok else 'NOT PASSED'}")
jo = opt("json", "")
if jo:
    json.dump(out, open(jo, "w"), indent=1)
sys.exit(0 if ok else 1)
