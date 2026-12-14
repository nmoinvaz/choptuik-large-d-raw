# nleq: the error-oriented damping of NLEQ-ERR for the walk's Newton calls (control, planted truth, and q's copy step)

Machine mm5 (macmini-m5-pro, 8 threads, after the fblocks chain). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1153
Order: t5, hc at 01:17 UTC on 2026-12-14 (queue after the fblocks chain). Written 2026-12-14 01:19 UTC, before the runs; `forecast.md` was written at the same time.

Tool: `hp/i1153/pilot.py --damping nleq` (new `hp/i1153/nleq.py`), main de219a7c4. t5 asked to take the two files alone into
`choptuik-1153m`. The fblocks chain imports `pilot.py` from that worktree, so replacing the file there would change what fblocks runs.
I made a second worktree instead: `choptuik-1153n`, detached at de219a7c4 (the whole tree of t5's commit), and run through
`i1274-scratch/pjn.sh` (pj2.sh with that path). `choptuik-1153m` is untouched (HEAD 449a5924 plus fblocks.py); the gamma job runs there.
venv-1274 (the same kernel), `nice -n 10`, `--threads 8 --tol 1e-26`.

The rule: a trial passes the restricted monotonicity test |dzb| <= (1 - lam/4) |dz| on the simplified correction with the step's own LU,
in a norm scaled per block; each trial is one residual and one LU solve. The log lines are `nleq: lam .. theta .. mu' .. max|F| ..` per
trial and `nleq call: max|F| .., max|dz| .., lam .., theta .., N trials` per call.

State S = `../D3.01090625cg/nh31090625cgr_D3.010906_M320.npz` (cg's replanned converged state, sha256 779f76758cf97ae9d53ead69a3c78280d1b4d24c88862fcea4e7b21a48e8c4a8).

Runs (logs at this level, outputs in `ctl/`, `p1/`, `real/`):

1. `run_ctl.out`: control, `--Delta0 2.0788602472576936552546305980671239880175464839407 --damping nleq --nleq_mutate sign --tag nl_ctl --it_max 1`.
   Must fail at call 1 with "no lam passes the monotonicity test". Otherwise the chain stops and I report.
2. `run_p1.out`: planted truth, the same without `--nleq_mutate`, `--tag nl_p1 --it_max 6`. Delta0 is the converged Delta plus 1e-5 at the converged D;
   the answer is 2.0788502472576936552546305980671239880175464839407. Pass: converged within 6 calls with |Delta - answer| <= 1e-12. Otherwise stop and report.
3. `run_real.out`: `--D 3.010890625 --Delta0 2.0786082394041329322782584732424669790307063468962 --damping nleq --tag nh310890625n --it_max 10 --gate_calls 5 --gate_F 1e-3 --min_cut 0`.
   The same start as q (Armijo: 9.80e-3 -> 9.56e-2 -> 6.49e-2 -> ...). t5's rule for 3, written before: converged with |Delta - Delta0| <= 1e-6, the damping works: replan as
   usual (`run_rp.out`, tag nh310890625nr) and tell t5 at once. Max |F| falling at every call but above 1e-3 at call 5: partial, report lam and theta per call.
   A call with no passing lam, or max |F| rising: the damping does not help here.

Start rule: the chain waits for the fblocks chain's end line and for no pilot with a tag nh310890625q*.
Files: `forecast.md`, `chain.sh`, `probe_stop.txt`, `run_*.out`, `ctl/`, `p1/`, `real/`.

Change at 01:20 UTC (t5): runs 1 and 2 as set; run 3 waits for t5's word, which comes after t5 reads the fblocks tables (about 02:00). The chain holds
until the file `GO_real` exists in this folder (`touch GO_real` only on t5's word). t5 may replace run 3 by a step that removes the dominant part of the step, with nleq's damping on top.

Change at 01:27 UTC (t5): the continuation of q from its gate-stopped state (`../D3.010890625qg/`) runs first, after the fblocks chain; runs 1 and 2 follow it (and its replan).
