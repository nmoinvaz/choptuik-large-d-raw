# I1239-mac/rulings/pr8: predictions, written before the runs (2026-12-21 08:46 UTC)

Branch hp/i1239-octo (wip/i1239-octo), on main 6a85d7fc: newton_od's plain path (1e797f42, rebased), then
junk_subspace_o on multisolver's subspace::weak_subspace with the octo-double LU, then newton_od's junk mode as an
octo-double ladder stage with the directions removed.

## newton_od_check.py (planted pinned root at T81/conv_pin5_D73.0000, M 32, tol 1e-60, it_max 12)

- plain: both engines converge; each end within 10 max(dz, 1e-100) of z*. PASS.
- junk (junk_w 8, delta_max 1e-2): at least one junk direction; both converge; each moves along V by at most
  1e-13 J0; |Delta_rust - Delta_py| within 10 max(dz) + 1e-13 J0. PASS. Unsure: whether D 73 has junk directions
  among the 8 weakest (if none, the case reports "nothing tested" and fails).
- --mutate=offset: both cases FAIL (rust's root is not z*: plain by max |z - z*|, junk by the Delta bound).

## subspace_check.py

- dd, qd: unchanged code paths, within the bounds as in pr6/subspace.log. od: within the bounds (sine and sigma
  relative to b_k <= 1e-6 at each checked cluster end). PASS.
- --mutate=lu, --mutate=sign, --mutate=seed: each FAIL in every case run (od included).

## octo_corrector.py planted and wall (ElimO, so the Python loop: no changed code is on their path)

- planted T129-win2/chain/anm_pin3_D180.5246.npz --qd 0 (judged on the residual alone): (a) PASS, 5 steps, od
  max|F| about 6.9e-42 < 1e-40 (I1056-dh610: 6.86e-42). Its Delta printed beside #1052's k1_off
  (1.700531269818162204386381200312492782858, an accept-natural run) and notes/OCTO_DOUBLE.md 5.4's
  (1.700531269818162204386381037834122353007), which differ from each other by 1.6e-28, so neither is a bound here.
- wall T129-win2/chain2/pred_pin3_D194.2746.npz: (b) PASS, od max|F| < 1e-36 in about 3 steps.
- Controls --mutate_offset qd and --mutate 10: not run here (over the Mac's CPU budget); for a Linux machine.

## Amendment 1 (written by 2026-12-21 10:12 UTC), before the check's junk run

- The first start, Delta's leading part times (1 + 1e-16), did not move it (1 + 1e-16 rounds to 1 in f64); the
  plain case keeps the original commit's start, z* rounded to double-double (6.1e-33 from z*).
- Probe (`dz0_probe.log`): from that start the first pinned correction is 1.1e-20, all of it along the 8 weakest
  directions (pilot: J0 = |dz0| = 1.12e-20, sigma 1.7e-24 .. 1.9e-16, every one junk). A start with Delta one ulp up
  gave a first correction of 1.0e-5 and pivots 4.5e-9 .. 1.1e9 against 2.9e-16 .. 1.1e9, so that start was dropped.
- The junk case's tol_dz 1e-45 is not reachable by either engine: V is good to its sines (about 1e-15), so the
  correction left after removing it floors near 1e-15 x 1.1e-20, whatever the removal's precision. The rust pilot ran
  10 min without ending and was stopped. The junk case now runs at tol_dz 1e-30 for both engines, from plain's
  start with unknown 0 moved by 1e-20 of itself (work outside V). Prediction: both converge in 1-3 steps; |Delta_rust
  - Delta_py| within the bound; --mutate=offset fires (the offset's 1e-30 in row 0 moves the root along non-junk
  weak directions, sigma near 4e-13, which carry Delta).
- plain ran first (`newton_od_plain.log`): PASS, 3 steps each at lam 1, ends 1.5e-108 apart.

## Amendment 2 (written by 2026-12-21 10:21 UTC), before the junk case's control

- junk ran (`newton_od_junk.log`): PASS, 1 step each, last dz 9.0e-32, ends 8.2e-36 apart, Delta 1.8e-40 apart.
- The plain control (`newton_od_plain_mutate.log`) fired: the rust end is 1.0e-30 from z*, but its Delta moved only
  7.5e-39. So the junk case's Delta-only criterion (bound 9.0e-31) could not see the offset. The junk criterion now
  compares the ends in every unknown, max |z_rust - z_py| <= 10 max(dz_rust, dz_py) + 1e-13 J0 (same bound), and
  the junk control adds 1e-26 rather than 1e-30 (a 1e-30 offset moves the end by about the bound itself).
  Prediction: the junk case still passes (8.2e-36 against 9.0e-31); its control fires with a gap near 1e-26.
