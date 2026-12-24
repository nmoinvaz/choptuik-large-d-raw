# I1326-ladder/high: echoing solutions three to five walked up to large D
Machine: macmini-m5-pro
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: choptuik-large-d branch wip/i1326-highladder, `hp/ladder_high_walk.py` over `hp/ladder_reduce.py`; M 32 except in fourth_M48 and fourth_M64. States are
octo-double form-S vectors (`load_o` of hp/octo_corrector.py). `D<D>.npz` is a D's last stage, `D<D>_h<k>.npz` an earlier one
with p1's harmonics up to k free; `<state>.jsonl` holds Delta, A and |F|. `logs/` holds the drivers' logs and forecasts.

| folder | what |
|---|---|
| third, third_250b | solution 3 at D 170 to 300 (known return); third_250b is D 250 to kf 9, restarted from third/D250_h7 |
| third_left | the same start with `--mutate=left`, which must fail |
| third_kf13 | points of the D 300 runs at kf 13, which did not solve |
| fourth, fifth | solutions 4 and 5, the tail tied by quotients (`--tail=5`), the quotient r7/r5 over r5/r3 from solved states (`quot_D<D>.json`) |
| fourth_77 | solution 4 again from each D's own state with a second kf 7 stage (`--kf=7,7`), whose tied tail starts from that D's own h7; at D 747 to 1291 the slope's refinement fails at kf 7, so those D keep the rows of `fourth` |
| fourth_kf9 | solution 4 at D 140, 200, 250, 300, 360, 519 with harmonics to 9 free: the check of the harmonic cut (D 519 did not finish) and the nodes of quotient 9 |
| fourth_q9 | solution 4 with quotient 9 from its own kf 9 states: D 140 to 519 with `--kf=7,7` (`quot/`, written by `hp/ladder_high_q9.py`), D 747 to 1291 with `--kf=5,5` (`quot_D<D>.json`) |
| fifth_kf9 | solution 5 with harmonics to 9 free; `scratch/fifth_kf9_two_stages/` holds its states after two stages, which are not converged |
| fifth_q9 | solution 5 at D 170 with quotient 9 interpolated from kf 9 states (the node check of that table fails) |
| fourth_M48, fourth_M64 | solution 4 at D 250 again at M 48 and M 64, one kf 7 stage from the row |
| restart_mutate | the D 747 restart with `--mutate=left`, which must fail and does |
| restart_1e-4 | D 747 to 1291 of fourth_q9 solved again with every weak direction shifted by 1e-4 |
| restart | the final states of solution 4 solved again with every weak direction shifted by 0.01, by the solver of ef3fef6e |
| rows_old | `ladder_high_D.csv` and its limit as they were before fourth_77 replaced solution 4's rows |
| fourth_plain, fifth_plain | the same walks with harmonics above the free ones held at predicted values; fifth_plain drifts off above D 74 and was stopped |
| scratch | patched copies of ladder_reduce.py for the two tests of the kf 11 crawl at D 250, each with its diff and log |
| old/fourth_tail | solution 4 at D 140 with a tied tail (`--tail=5`), stopped: kf 7 did not converge |
