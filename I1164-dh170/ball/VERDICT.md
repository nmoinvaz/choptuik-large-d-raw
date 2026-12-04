# VERDICT: I1164-dh170/ball

Run on dh170 only (Linux x86-64, python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0).
Code: branch `wip/i1164` at 34749229, 21 commits on origin/main 24430df0.
Mac and win2 were not run. "The extended paths agree bit for bit on the three machines" is open until they are.
An independent review is required before any merge and has not happened.

## What was routed

| Family | Scripts | Calls |
|---|---|---|
| normalization ref | `lin_check`, `krawczyk` | positive-base ball powers, `gamma`, `hypgeom_u` |
| B5 | `b5_bounds`, `b5_label`, `b5_jump` | ball `sin`, `cos`, `exp`, `log` |
| B7 | `b7_adjoint`, `b7_ift` | same |
| B8 | `b8m_lc`, `b8m_bounds`, `b8m_h8`, `b8_bounds` | same |
| entire | `entire_cert_rig`, `entire_cert_omega` | ball `exp` |
| route 3 | `route3_head`, `route3_bound` | ball `exp`, `log` |
| family_amps | `family_amps` | ball `exp` |
| libm constants | `b5_bounds`, `b7_ift` | three stored constants formed from arb, with a check against the stored ones |

The routing is `la.exp`, `la.sin`, `la.cos`, `la.log`, `la.pow_pos`, `la.gamma`, `la.hypgeom_u`, `la.fcos`, `la.flog`.
Each takes the old ball method in `--la=numpy` and detla's exact-argument FLINT evaluation (WORKPREC 212) in flint mode,
which is the default.

## Control: planted platform switch

`DETLA_LA_PERTURB_BALL=N` moves the midpoint of every numpy-mode ball result by 2^-N of itself (N = 1: 2^-(prec-8)) and
the float `fcos`/`flog` results by one ulp. The flint mode ignores it. A routed family passes when the numpy output
changes and the flint output does not.

| Id | Command | N | numpy output changes | flint output changes |
|---|---|---|---|---|
| A1 | `b5_label.py --json` | 40 | yes (json) | no |
| A3 | `b5_jump.py --json` | 40 | yes (json) | no |
| A4 | `b5_jump.py --h8log=...1e7` | 40 | yes (json) | no |
| B3 | `b7_ift.py ... 1e7` | 1 | yes (json) | no |
| C2 | `b8m_bounds.py 4 73.89` | 10 | yes (out) | no |
| C3 | `b5_bounds.py` | 1 | yes (json) | no |
| C4 | `b8m_h8.py` | 1 | yes (out) | no |
| D1 | `b8m_lc.py --lip` | 10 | yes (32 lines) | no (0 lines) |
| E1 | `entire_cert_rig.py planted` | 10 | yes (out) | no |
| E2 | `entire_cert_omega.py planted` | 10 | yes (out, exit 1) | no |
| E3 | `entire_cert_omega.py real` | 10 | yes (out) | no |
| F1 | `route3_head.py --lemmas` | 10 | yes (out, exit 1) | no |
| G1 | `route3_bound.py --constants` | 10 | yes (2 lines: P 163996 to 164156, C_p 4.76611e6 to 4.77076e6) | no (0 lines) |
| B1 | `b7_adjoint.py point` | 10 | yes (json, 1 line) | no (0 lines); the flint `B1.json` equals the stored `b7_box_point.json` |
| H1 | `family_amps.py` | 10 | yes (32 lines) | no (0 lines) |

Files: `planted/` (A..F from `pert*.sh`, with `summary*.txt` and the comparison scripts `pertcmp*.py` in `tools/`),
`planted/x_*` (D1, G1, B1, B2, H1 from `pertx.sh`, compared by `pertxcmp.py` and `pertxcmp2.py`).

Not reached by the control:

* B2 (`b7_adjoint.py adjoint`) reaches no routed ball call: p = 10 and p = 0 give the same output in both modes.
* F3, F4 (`route3_bound.py --lemmas`, `route3_head.py --scope`) reach no routed ball call.
* C1 (`b8_bounds.py 4 73.89`) raises `ValueError: c lower bound` in every mode on main as well. Its routed calls were
  never exercised by a run, and their control is still open. Pre-existing.

## Control: numpy mode reproduces main

`chains.sh` runs seven chains (A..G, 24 commands) in three trees: main (`out_oldnp`: main in numpy mode, `out_old`: main
in flint mode where main has it), the branch with `--la=numpy` (`out_np`, `out_np2`) and the branch in flint mode
(`out_fl`, `out_fl2`). The branch in numpy mode reproduces main for A..G, G.2 included (0 differing lines on 35).
Timings are ignored in the comparison (`cmpjson.py`, `pertxcmp.py`).

## Flint mode against the stored outputs

The flint-mode output agrees with the numpy-mode output on every output except the following. Flint reproduces the stored
`b7_box_point.json` and `b7_adjoint_point.json` bit for bit, and main in numpy mode does not.

| Output | Moves | Cause |
|---|---|---|
| `b7_ift.json` | 470 of 1024 leaves, at most 1.8e-7 relative; C7 -1.5e-8; the log is identical | wide-ball radius of detla's sin and cos |
| `b8m_lc_K4.log`, `.out` | 27 of 262 leaves, at most 5.4e-15 | not attributed |
| `b8m_lc_lip.json` | none | |
| `b5_bounds_k0.3_Z0.0085.json` | 82 of 133 leaves (timing aside), up to 2.66e-3 relative | wide-ball radius of detla's sin and cos |

The two regenerations committed (`f0a33c61`, `34749229`) are in `regen/b7_ift_flint/` and `regen/b8m_lc_flint/`; what
they replace is in `regen/stored_before/`.

## Finding: the b5_bounds regeneration is not 1e-15-level and was not committed

t5's order expects the three scripts to move at the 1e-15 level. `b7_ift` moves at 1.8e-7 and `b5_bounds` at 2.7e-3.
The cause is the radius of detla's `sin` and `cos`: on a ball of radius rho they are looser than FLINT's own by O(rho^2),
and they return `arb(0, 1)` when rho >= 1.5. `b5_bounds` evaluates `sin` and `cos` of wide balls, and the certified enclosures widen. Every certified flag stays True.

| Quantity | Stored | Flint mode |
|---|---|---|
| Lambda | 0.9663 | 0.9664 (0.96636) |
| forcing F | 1.159e7 | 1.16e7 |
| R_Phi | 91.46 | 91.59 |
| TF | 4.15 | 4.151 |
| R_C | 3.426 | 3.426 |
| super-solutions | | +0.1 to +0.3% |

The regenerated files are in `regen/b5_bounds_flint/`, with `b5_bounds_flint_regen.patch` (`git apply` on the stored
files). Readers of the b5_bounds json move with it (`regen/downstream_of_b5_bounds_flint/`):

| Reader | Moves |
|---|---|
| `b5_jump.json`, `b5_jump_d0_1e6.json`, `b5_jump_d0_1e7.json` | 1.9e-3 relative, 4 leaves each (x_Phi 40806.5 to 40884.6, C_E e^76.9399 to e^76.9417) |
| `b5_threshold.log` | x_P 169.6 to 169.9, x_F 3.973e4 to 3.98e4, delta_ref x_Phi 9.181e4 to 9.196e4; superposition check 3.13e-3, PASS in both |
| `b7_ift` input | the jump json above |
| `b5_path`, `la.py` selftest constants | unchanged |

Quoted numbers that would change: `proof/B5_inner.md` section 5.2 (table 0.9663, 91.5, 4.15; lines 414, 415, 421, 567, 572,
603), `proof/C_selection.md:725`, `notes/P2_remaining.md` 615-618. `check_numbers.py --selftest` passes on the stored
files either way.

Options for t5:

1. Apply the patch and cascade: `b5_jump` x3, `b5_threshold`, `b7_ift` input, the quoted bounds (392 to 393 and the rest above).
2. Tighten detla's `sin` and `cos` on wide balls first (an endpoint-hull evaluation, `tools/proto_wide.py`: at most 1.6e-5
   relative on `b5_bounds`). That changes `data/detla_vectors.json` from #1159, which then needs its own review.

## What is not covered

* Ball `**` with a non-literal exponent, function-level imports, and `abs` of a complex are blind spots of the scanner
  (`check_la_sites.py`), not routed.
* `precond` and the wide-box modes (`boxtest`, `miranda`, `linear` of `validated_int`) are not routed.
* Ball `asin`, `gamma`/`lgamma`/`digamma`/`zeta` outside the normalization ref, `sinh`, float `**` and `__import__` stay
  exempt in the scanner, each with its reason.
* The sympy `.exp` attribute was reclassified as not a ball call (`dec3a6d5`).
* The platform assumption (exact-argument FLINT functions agree across platforms) is tested here on one machine. The
  earlier #1159 probe found Mac and dh370 differ at balls of radius 1e-6 and 1e-5 and win2 equals dh370.

## For Mac and win2

From the branch's `solver/proof`, with `OPENBLAS_NUM_THREADS=1`:

```
python3 detla.py --selftest
python3 flint_probe.py --la > probe_la_<machine>.txt
diff <(grep -v '^#' probe_la_<machine>.txt) <(grep -v '^#' probe/probe_la_dh170.txt)
```

The probe output has 580 lines (280 at small radii and 300 `exact k=` lines). The `exact k=` lines are the ones that must
agree bit for bit. A difference on a line at small radius is the known Mac result and is not new.
