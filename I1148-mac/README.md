# I1148-mac: Track B2 (large-D formulation with D-independent conditioning), planted-truth tests and real-data runs

Machine: Nathan's Mac (Apple silicon), python-flint (arb/acb). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1148

- `g0/`: G0 of hp/trackb2/PLAN.md, the nearest complex singularities of form S's centre series (hp/trackb2/g0_sing.py).
- `t1/`: T1, the free field through the path code (`t1_run.log`, `t1.json`, `t1.csv`), and its controls
  (`t1_control_inside.log`, `t1_control_n.log`, `map_map.txt`). The main run started at 16:21 UTC from the working tree
  on 4b29da29; its changes went into 69390974 (16:41), with later form-S edits. The controls ran from 4b29da29 itself.
- `t2/`: T2's pilot at D 10³ and 282 bits (`t2_D1000_b282.log`, hp/trackb2/t2_mms.py at 69390974), which failed, and
  `diag/`: the rows' response to Δ (t2gain*.py, run from a scratch folder with hp/trackb2 at 69390974 on the path).
- `t2a/`: T2 amendment (a) (hp/trackb2/PLAN.md). `precheck/`: its start, one path without tangents
  (`t2a_precheck.py`), and the path's cost per step (`t2a_pathcost.py`), run from a scratch folder with hp/trackb2 at
  69390974 on the path. `pathcost_D4000.out` was stopped after 5 steps. The runs (`t2_D*.log`, `t2a_slot.sh`; a16726ce)
  failed at the first Newton step and the rest were stopped. `jaccheck/`: the tangent Jacobian against forward
  differences of whole paths, and the first Newton step against the known offset.
- `t2x/`: T2 amendment 3 (hp/trackb2/PLAN.md), measured at the manufactured solution X* without Newton
  (`t2_atstar.py`, `t2x_jobs.sh`; 20de98da). `atstar_D1000`, `atstar_D4000`: the main runs. Controls: `_inside`
  (whose path did not converge, so the control is invalid), `_rc0.7` (killed by its CPU cap, exit 152) and
  `planted_curv`. `atstar_planted`: the planted basin test. `_xi10.09995`: x0 fixed in x, reported only.
  `t2x_verdict.out`: amendment 3's verdict (FAIL on the invalid `_inside`). `_inside_series`: the inside control read
  from leg 1's centre series (amendment 4, 53c875cb; `_crash_fb13b11b.log` is its first try, which divided by the
  vanishing rows' norm). `t2x_verdict_am4.out` and `t2x_verdict.json`: the verdict with it, PASS. `pilot/`: the refactor check against `t2a/jaccheck`, and the planted test's
  pilots. `planted_pilot.log` and `planted_pilot2.log` come from an uncommitted one-direction version that was replaced
  before 20de98da; `planted_pilot3*.log` come from the committed version.
- `t2b/`: design data for the harmonic levels (b). `probe/`: J* in harmonic coordinates and each level's own basin at
  D 10³ and 4·10³ (hp/trackb2/t2b_probe.py; the logs say "uncommitted" because the runs started before the file's
  commit, 91e20532, which holds the same file). `synth/`: the nested level solver (t2_levels.py, ad5da23b) against one
  level on a synthetic map built from the probe (`t2b_synth.py`, committed later as hp/trackb2/t2b_synth.py).
- `trackb2_levels.csv`: the levels' own basins and the synthetic tests (hp/trackb2/levels_csv.py).
- The D 4·10³ logs in `t2a/` hold only their start lines: those runs were stopped when (a) failed.
- `trackb2_xstar.csv`: every quantity of the `t2x/` runs (gain, curvature, basin and the rest).
- `trackb2.csv`: every number of the track (D, M, P, kappa, kappa_raw, cost_s, Delta_M, Delta_record, diff, test).

Inputs of `g0/`: the #1098 ladder records `I1098-mac-a/ladder_records/D{250,1000,4000}/release_ls_h{31,31,23}_D*.0000.npz`
of this repository (blobs 32b25094, 03758472, e5fddc61), not copied here.
