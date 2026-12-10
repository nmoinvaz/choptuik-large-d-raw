# D 3.72 M 160 -> 192 with a node at 0.9, ks 600, --jac=f64, 8 threads: reading and predictions written 2026-12-10 12:58 UTC before the start (t5's order of 12:58 UTC)
## 1. fail_tails on the converged D 3.72 M 160 state (the lift's start, inputs/lift1231_D3.7200_M160.npz, |F| 2.6e-29), at its own ks 250 and at ks 600
| ks | \|F\| (block) | tail_h | tail_c | ratio_h | ratio_c | reading |
|---|---|---|---|---|---|---|
| 250 | 2.6e-29 (block 4 of 0-13) | 1.5e-41 | 5.6e-61 | 0.710 | 0.218 | none |
| 600 | 2.6e-29 (block 4) | 2.7e-99 | 5.6e-61 | 0.683 | 0.218 | none |
ratio_h of the converged M 160 state is 0.71 at ks 250 and 0.68 at ks 600, below 0.9. So the radius reading (ratio 0.98 = last node 0.8 at the edge of convergence) does not hold for the converged state:
with the same last node 0.8 its horizon series falls 0.68-0.71 per order, a radius of about 0.2/0.7 = 0.28 (t5's model: ratio = distance to the horizon / radius), not 0.204.
The ratio 0.98 belongs to the unconverged M 192 state (the two f64 steps at ks 1200), 0.89-0.93 to the six ks 250/400 checkpoints; those states' horizon series are slower than their converged M 160 start.
Written either way, as ordered.
## 2. Pilot
Command (run_point.py, HP choptuik-i1153m3/hp, venv-macm3-i1153): highm_check.py lift --M=192 --start=inputs/lift1231_D3.7200_M160.npz --threads=8 --tag=lift1231n9 --no_dtau_timing --ks=600 --jac=f64
--nodes=0.005,0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.8,0.9 --renode_h=0.001 (the 13 nodes of the start plus 0.9), fresh out and tag (new checkpoints), the default it_max 14.
- Re-node at M 160 (Taylor steps 0.001 from 0.8 to 0.9): completes, |F| after it large but finite: 75%. (The code comment says the default step 0.004 blew up at M 160, |F| 8e9.)
- ratio_h of the new state at the node 0.9, tail at ks 600: by t5's model 0.49 (0.1/0.204); by the converged state's own ratio (0.71 at 0.8 gives radius 0.28) 0.1/0.28 = 0.36. Prediction 0.35 to 0.5; tail_h at ks 600 below 1e-100 (0.5^600 = 2e-181 times the start term); tail_c unchanged (centre nodes the same).
- Calls: the earlier M 192 pass 1 started from the same kind of start (|F| 1e-5 to 1e-6 expected after re-node and resampling); pass 1 to 1e-14: 3 to 5 calls (the first full steps lam 1 cut it 1e3+), re-plan, pass 2: 2 to 3 calls. 6 to 8 calls of 150 to 300 s at 8 threads (the 15th block adds 7% to a call).
- Converges in both passes to 1e-28: 45%. Call 1 fails to cut by 10x (stop rule): 25%. Re-node blows up: 15%. Memory 2 to 3 GB.
- Wall: 2200 s (1300 to 3500); stop limit 2x = 4400 s.
- Delta(192) - Delta(160), if converged: 1e-16 (1e-17 to 1e-15), as in desk/pred_D3.72_ks1200.md.
