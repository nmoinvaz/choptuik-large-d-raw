# I360-win2/m7_cert015: the M = 7 C² point certificate on the path ρ = ξ₁ = 0.15

Machine: win2 (Core Ultra 7 265K, 20 cores, 95 GB, Windows 11). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/360. Order: Nathan, 2026-12-21: "redo the M = 7 point
certificate with CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 on win2 (~2 h); it replaces the current path". Run over hc by
a subagent of t5.

- Code: choptuik-large-d branch `wip/i360-cert015`, commit b8559983 (on main a541c3ab): the kit
  `solver/proof/m7_c2_kit.sh` follows `CERTIFY_M_RHO` and `CERTIFY_M_XI1`, names the stored inputs of another path
  `data/*_r<rho>_x<xi1>.json` and gains an `inputs` stage that makes them; charts and finite differences record their
  path, and the box run, combine, d2check, corner and corner_d2 refuse a record of another path (exit 2). Worktree
  `C:/Users/nathan/Source/choptuik-i360c`.
- Python: `C:/Users/nathan/Source/venv-i1274` (Python 3.14.10, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, numpy
  2.5.4), one BLAS thread, BelowNormal priority.

Why: y+ has singularities near the arc |u| = 25 (u = 1/ξ², so |ξ| = 0.2) and within about 1 of the real axis at
u = 20-40 (F778, raw `I360-mac/m7_sing` 312d9e646), so lemma 6b1's covering cannot use the arc at 0.2, and lemma 6a(7)
is not established at ξ₁ = 0.3 (F780). On the path ρ = ξ₁ = 0.15 the arc is at u = 44 and there is no real leg.

## Step 1: the path's inputs and the pilot (registered 2026-12-21 16:22 UTC, before the runs)

`step1.sh` (started by `step1.cmd`):

- `prep/`: `m7_c2_kit.sh prep setup inputs` with `CERTIFY_M_RHO=0.15 CERTIFY_M_XI1=0.15 JOBS=10`: the centre check on
  the 0.15 system (`m7_zero_mp.py check --rho=0.15 --xi1=0.15 --mixed` at the stored zero `data/M7_zero_mp.json`),
  the 32 finite-difference points, their combination, the chart, and the widths rule's P_i for the kit's box.
- `pilot/`: the main box (h 1e-14; w 1e-29, 1e-31, 1e-32) for 400 steps at Taylor orders 28/16, as
  `I360-dh610/order_pilot/`: `p020` on the old path with the stored chart (this machine's baseline, run beside the
  inputs), then `p015` on the new path with the new chart.

| run | pass | forecast | range | basis |
|---|---|---|---|---|
| `in_centre` | CHECK PASS: largest full Newton step <= 1e-20 | 1e-43 | 1e-50 to 1e-30 | 1.0e-43 on the 0.2/0.3 system (`data/M7_zero_mp_check.json`) |
| 32 `in_fd` points | exit 0 | 5 min each | 3 to 10 min | 465 s each on dh610 on the 0.2/0.3 path |
| `in_widths` | INFO | the kit's box has max P_i <= 0.12 | 0.01 to 0.5 | the rule chose this box on the 0.2/0.3 path |
| `p020` | INFO | the radii of dh610's `ord28.json` (centre max\|q\| 4.34e-47, V0 1.04e-26, W 5.09e-12 at ray t 0.032888) bit for bit | | same code path and arithmetic |
| `p015` | centre max\|q\|, V0 and W radii at step 400 each at most 2 times `p020`'s | within 1.1 times | 0.5 to 2 times | the first 400 steps stay near \|ξ\| <= 0.06 on both paths; only the chart (C, Γ) differs |
| s per step | | 3 | 2 to 5 | 3.68 on dh610 |

Stop: `in_centre` fails, or `p015` fails its bar. Then no full run, and the subagent reports to t5.

What the pilot cannot see: the arc at 0.15, where the box's widths grew most on the old path (V0's radius from 8e-19
to 2e-6 across the arc at 0.2). The full run's main box log is read there.
