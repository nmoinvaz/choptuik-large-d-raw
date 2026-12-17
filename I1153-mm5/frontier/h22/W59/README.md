# W59: point 60, D 3.0090625, lane B, started from the BUILT state (t5 m441), written 2026-12-17 06:04 UTC before the start

Start type that runs: **built start** (`W59/build/nh3090625h22wbs_D3.009063_M320.npz`, sha256 0ba5ddf3dcfd72f9...), no `--D` and no `--Delta0` (the state carries its own D 3.0090625 and cubic Delta0 2.0494223765386409351724287985119424241802891788185).
Lane A's W60 (D 3.00903125) runs from a copy start at nearly the same D on the same kept chart.

| gate of the build | value | bar | role in m441 |
|---|---|---|---|
| state 0 max\|F\| | 1.286e-4 | 1e-3 | gated, pass |
| B1 model margin (reported) | 1.2148e-4 (0.24 eps0) | 4.0e-4 (0.8 eps0) | reported, not gated |
| B2 kernel margin (reported) | 1.2148e-4 | 3.5e-4 (0.7 eps0) | reported, not gated |
| B2 consistency clause, model vs kernel | 0.00 | 5e-5 | gated, pass |
| KEEP (h, h', plan bit for bit W57's) | pass | | gated, pass |

Correction of m439 (t5 m441): m439 gated the build on "B2 pass". B2's first clause is the kept chart's margin again (0.7 eps0 in place of B1's 0.8 eps0), so it says nothing about built against copy: W59's kernel margin 1.2148e-4 against its 3.5e-4, and lane A's W60 copy start on the same chart has margin 1.259e-4. Both margins are reported, not gated. The gates for W59 are state 0 max|F| <= 1e-3, B2's consistency clause and KEEP.

Build run: `build_start_b1rep.sh` (sha256 5feac2303588f005...) with `march_rn_b1rep.py` (sha256 17f38de40a992b98..., worktree choptuik-1153q i1153/, kept where it is; diff in h22/m439/), 92 s march, 2771 tilted steps (plan Z1 kept). The gates' B2 line in the log reads FAIL because of the margin clause; the controls: sign, zero rc 1 with B2 FAIL (kernel not finite), keep rc 1 with KEEP FAIL.
Everything after the start is unchanged: tol 1e-26, call cap 8, walk check (bar 5e-11), m426's rerun rule. If W59's walk check fails, lane B stops and t5 is told; no retry from the copy without t5's word.
