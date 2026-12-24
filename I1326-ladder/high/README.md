# I1326-ladder/high: echoing solutions three to five walked up to large D
Machine: macmini-m5-pro
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: choptuik-large-d branch wip/i1326-highladder, `hp/ladder_high_walk.py` over `hp/ladder_reduce.py`; M 32. States are
octo-double form-S vectors (`load_o` of hp/octo_corrector.py). `D<D>.npz` is a D's last stage, `D<D>_h<k>.npz` an earlier one
with p1's harmonics up to k free; `<state>.jsonl` holds Delta, A and |F|. `logs/` holds the drivers' logs and forecasts.

| folder | what |
|---|---|
| third, third_250b | solution 3 at D 170 to 300 (known return); third_250b is D 250 to kf 9, restarted from third/D250_h7 |
| third_left | the same start with `--mutate=left`, which must fail |
| third_kf13 | points of the D 300 runs at kf 13, which did not solve |
| fourth, fifth | solutions 4 and 5, the tail tied by quotients (`--tail=5`), the quotient r7/r5 over r5/r3 from solved states (`quot_D<D>.json`) |
| fourth_77 | solution 4 again from each D's own state with a second kf 7 stage (`--kf=7,7`), whose tied tail starts from that D's own h7; at D 747 to 1291 the slope's refinement fails at kf 7, so those D keep the rows of `fourth` |
| rows_old | `ladder_high_D.csv` and its limit as they were before fourth_77 replaced solution 4's rows |
| fourth_plain, fifth_plain | the same walks with harmonics above the free ones held at predicted values; fifth_plain drifts off above D 74 and was stopped |
| scratch | patched copies of ladder_reduce.py for the two tests of the kf 11 crawl at D 250, each with its diff and log |
| old/fourth_tail | solution 4 at D 140 with a tied tail (`--tail=5`), stopped: kf 7 did not converge |
