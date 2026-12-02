# I1107-mac: form S at negative n = D - 2, the symbolic checks of step 1 and the solves toward Delta's singularity near e = -0.055

Machine: the Mac (macOS, Apple M-series laptop; at most 2 processes at nice 10). Run by t5o, a helper of the
coordinator t5, from 2026-12-02. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1107

Code: branch `wip/i1107-negn` of choptuik-large-d, scripts in `hp/i1107/`, the note `notes/NEG_N.md`. Python:
`~/venv-314/bin/python` (sympy 1.14.0, mpmath 1.3.0, numpy 2.5.4, scipy 1.18.1).

## step1/ (2026-12-02 16:05 UTC)

`negn_derive.py` from `hp/i1107/`, five symbolic checks, each with a control `--mutate=N` that must fail its check:

```
python3 negn_derive.py             # step1/negn_derive.log: 5 PASS, exit 0
python3 negn_derive.py --mutate=N  # step1/mutateN.log: check N FAIL, the others PASS, exit 1 (N = 1..5)
```

| log | 1 coupling 2n | 2 P = sqrt(n) p | 3 slow solution at n < 0 | 4 centre resonances | 5 SSH sigma | exit |
|---|---|---|---|---|---|---|
| negn_derive | PASS | PASS | PASS | PASS | PASS | 0 |
| mutate1 (kappa = n) | FAIL | PASS | PASS | PASS | PASS | 1 |
| mutate2 (a p^3 term) | PASS | FAIL | PASS | PASS | PASS | 1 |
| mutate3 (K > 0 at n < 0) | PASS | PASS | FAIL | PASS | PASS | 1 |
| mutate4 (parity broken in E4) | PASS | PASS | PASS | FAIL | PASS | 1 |
| mutate5 (g = K in sigma) | PASS | PASS | PASS | PASS | FAIL | 1 |

What they establish is in `notes/NEG_N.md` section 1.

## step2/ (2026-12-02, from 16:20 UTC)

The double-double solver `negn_dd.py`, the continuation driver `negn_cont.py` and the march `negn_march.py`, all in
`hp/i1107/`. The bars are in the amendment https://github.com/nmoinvaz/choptuik-large-d/issues/1107#issuecomment-7352052112.

`planted.csv` (bars 1-2; logs in `planted/`): Bratu's fold and the pole control `u'' + mu u = 1`, both through the same
driver and classify. Each is also judged by the other's criteria, which must FAIL (exit 1).

```
python3 negn_cont.py planted bratu                    # PASS, exit 0
python3 negn_cont.py planted pole                     # PASS, exit 0
python3 negn_cont.py planted bratu --criteria pole    # FAIL, exit 1 (the control fires)
python3 negn_cont.py planted pole --criteria bratu    # FAIL, exit 1
```

`validation_D30.csv` (bar 3; logs in `validation/`): Newton at D 30.0688 from hp's M 48 state
`hp/data/modecount_state_D30.0688_M48.npz`. M 16 ran on the Mac with the full-grid code (a6c3238d), and M 20 on dh610
with the half-grid code (9483221c). The full-grid code's residual had noise of about 1e-20 from the horizon series,
because L_k is near-singular on the even subspace, which p does not use. That noise is why M 16 stopped at 1.3e-20.

`validation_D30_jP.csv` (amendment 2; logs in `validation/`): the same Newton at M 16 with P₁ truncated to its odd
harmonics j ≤ jP (`negn_dd.py --jP`, cfc675f5), on the Mac. `diff_full_M16` is against the untruncated M 16 solve above.

```
python3 negn_dd.py state ../data/modecount_state_D30.0688_M48.npz --M 16 --kc 220 --ks 160 --xm 0.46875 --jP 9 --it 8 --procs 2
```
