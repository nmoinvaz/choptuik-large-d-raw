# I1235-mac: the ladder band and the 22-point fit again, after #1235 corrected D 20000's and D 32000's records

Machine: the coordinator's Mac (macOS, M-series laptop), 2026-12-10 08:39 UTC. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1235

The records of D 20000 and D 32000 were written again (I1098-mac-a/ladder_records, raw 124a71962): the h17-h23 run's pending
term is #1235's joint pending dDelta solved on the true residual, and D 32000's record takes its k* stage. err_sum goes from
5.52e-26 to 1.77e-25 at D 20000 and from 1.81e-25 to 2.50e-25 at D 32000. Everything below is main's code (hp/ladder_fit.py
with --dmax, hp/i1087/predict.py, hp/i1087/ladder_band.py) on those 23 records, venv with python-flint, one process, nice 10.

- `band23/`: hp/i1087/predict.py for the 211 targets of hp/data/ladder_fit_band.csv, in the eight runs of
  I1220-win2/table_branch2/band23 (same targets per run, --seeds=40 --sigma0=1e-25, --shift_record 1291, 2828 and 5555
  for D 1414, 2828.43 and 5656.85). Every run exits 0 with both controls fired, except D 1414, whose coverage check fails
  as before (exit 1). Against the band before: Delta moves by at most 0.021 of its E (D 5656.85), E by -1.6% to +3.5%.
- `planted_X22/`: F of the 22-point ladder (D 250-20000) recalibrated with D 20000's rel 1.77 in place of 0.55
  (`ladder_X22_1235.args`; command: `ladder_fit.py planted --ladders=X <args> --sigmas=1e-25 --seeds=20
  --truths=P@0.055,P@0.1,P@0.02,P@0.00505,B@0.055 --vars=e`). F = 3.2147 (was 2.8423). Control: the same command with
  hp/i1108/ladder_X22.args reproduces the stored F 2.842270783886973 bit for bit (`control_stored_rel_e.*`).
- `fit22/`: `ladder_fit.py real I1098-mac-a/ladder_records --vars=e --F=3.21474 --dmax=20000`. Delta_inf keeps its 25
  digits 1.643893745125357513722869; E 1.87e-24 (was 7.8e-25); leave-one-out +0.44 at D 1e4 and -0.35 at 2e4 (were +0.51,
  -0.38). Control: without --dmax the fit takes 23 points (`control_no_dmax.json`).
