# I1164-dh170/ball: the ball transcendentals routed through la, with controls, probe output and regenerated outputs

Machine: dh170 (Linux x86-64, python 3.14.10, numpy 2.5.4, python-flint 0.9.0). Only this machine was run.
Mac and win2 were not: the acceptance line "the extended paths agree bit for bit on the three machines" is open until
t5 or another runner reproduces the probe output below on them.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1164 (order by t5, 4 Dec 2026, after the #1158 lascan merge).
Branch `wip/i1164`, from origin/main 24430df0, pushed at 34749229. Worktree `~/Source/choptuik-1164`.

## Criteria (from #1164 and t5's order, written before the work)

1. Every ball `sin`, `cos`, `exp`, positive-base power, `gamma` and `hypgeom_u` that feeds a stored certificate output is
   replaced by an exact-argument FLINT evaluation (detla) behind `la.py`, whose default mode is flint.
2. Every replaced ball encloses the true value at the probe's points (`flint_probe.py --la`).
3. `--la=numpy` (or `DETLA_LA=numpy`) reproduces the old outputs: the stdout and JSON of main's script, apart from timings.
4. Each routed family has a control that fires: under a planted platform switch (`DETLA_LA_PERTURB_BALL=N`, which shifts
   every numpy-mode ball midpoint by 2^-N of itself) the numpy-mode output changes and the flint-mode output does not.
5. The three libm constants are correctly rounded values from arb with a check that they equal the stored ones.
6. `check_la_sites.py` and its `--selftest` exit 0; `check_numbers.py --selftest` and `check_links.py` pass as before.
7. The three scripts routed in #1164 (b5_bounds, b7_ift, b8m_lc) run in flint mode by default and their stored outputs are
   regenerated, with what moves listed.
8. An independent review is required before any merge.

What the result does not claim: that exact-argument FLINT functions agree across platforms (tested here only at the
probe's points on this machine, plus the stored vectors); that wide-ball results equal FLINT's native ones (detla's sin
and cos on a ball of radius rho are looser than FLINT's by O(rho^2), see VERDICT.md).

## Contents

```
VERDICT.md      the result per family, the b5_bounds finding, what is not covered, the Mac and win2 steps
probe/          flint_probe.py --la output (580 lines), detla_vectors.json, selftest and scanner outputs at 34749229
chains/         chains.sh outputs: out_oldnp (main, numpy), out_old (main, flint), out_np, out_np2 (branch --la=numpy),
                out_fl, out_fl2 (branch, flint)
planted/        planted platform switch: numpy_<N>, flint_<N> (ids A1..F4), x_numpy_<N>, x_flint_<N> (B1, B2, D1, G1, H1)
regen/          stored_before/, b7_ift_flint/, b8m_lc_flint/, b5_bounds_flint/ (not committed), downstream_of_b5_bounds_flint/
tools/          chains.sh, pert*.sh, pertx.sh, the comparison scripts, proto_wide.py (endpoint-hull sin and cos), regen_lc.sh
```

The planted-run directories hold the output files only. Each run used a copy of the branch's `solver` tree, from
`pert/base` (`pert.sh`, N = 1 only, before la.py took N > 1) or `pert/base40` (`pert10.sh`, `pert40.sh`, `pertx.sh`); `la.py`, `detla.py` and `b5_bounds.py` of
`base40` equal those at 34749229. To repeat a run, copy a checkout's `solver` there and run the script, which writes
under a `pert/` directory beside it.
