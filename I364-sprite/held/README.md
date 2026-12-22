# I364-sprite/held: B8's data and f1 at M = 1, 3 and 5, the (H8)(ii) floor and the lever tables with them (#364)

Machine: Fly sprite (x86-64 Linux, 8 cores), task `wip/i364-held`, started 2026-12-22 06:34 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364.
The notes are proof/B3_scope.md section 12. The scripts are `solver/proof/n0_held.py` and `n0_levers.py` (`--f1`, `--b8floor`).

- `forecast.md`: the forecast and the bars, written 06:41 UTC, before any M = 3 run; its addendum (06:45 UTC) records two bars changed after M = 1.
- `check_M1_*.log`, `check_M3.log`, `check_M5.log`, `exit_codes_M1.txt`: the planted checks and their mutations (exit 1 when caught).
- `lead_M{1,3,5}.json`, `outer_M{1,3,5}.json`: B8's leading data, d0, h and the remainder part of delta_Phi.
- `scan_arc_d0_{0,1e7,2e7}.log|out`, `h8_arc_d0_*_L{45,50}.out`: B8 in arc mode and (H8)(ii) at M = 1 (reruns, equal to P7_scope.md 4.4.7).
- `floor_M*.log|json`, `dref_M*.log|json`: the (H8)(ii) floor and its dependence on delta_ref.
- `inner_M3_small_u.*`, `inner_M5_small_u.*`, `inner_M1_mid_u.*`: n0_inner.py's actual x_Phi at small u* (z0 5e-4, 3e-4, 2e-3).
- `f1_M*_*.json`: the majorant and f1 (`fracs`: three distances from Z_max; `bigZ`: the sampled root at the lever's rows; `grid12x25`: the finer grid;
  `certdata`: M = 1 with the certified (H8) data).
- `arch_M*.log|json`: ln n0 in B(1)'s architecture with the measured terms.
- `levers_M{3,5}_{r,inv}_{held,f1m}_{none,floor}.log|json`, `levers_M1_floor.*`: the lever tables.
- `default_identity/`: the four default commands of n0_levers.py before and after the two new flags (cmp: identical).
Inputs not made here: `~/raw364f/I364-sprite/inner_M{1,3,5}_u*.json` (the inner runs of section 10) and `~/raw364g/I364-sprite/margin/margin_M*.json` (section 11).
- `scan_arc_d0_1e7_K{5,6}.log|out`, `outer_M1_K{4,5,6}.json`: B8 in arc mode at K = 5, 6 and the actual constants at K = 4, 5, 6 (the proportionality of certified to actual h_S).
