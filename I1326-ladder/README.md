# I1326-ladder: echoing solutions two to seven near D 45 to 140 at M 32, by Lyapunov-Schmidt reduction
Machine: macmini-m5-pro (third, fourth, fifth, seventh), win2 (sixth, second), Mac (starts)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: choptuik-large-d branch wip/i1326-curve, `hp/ladder_reduce.py` and `hp/ladder_start.py`. States are octo-double form-S vectors
(`load_o` of hp/octo_corrector.py). `D<D>.npz` is the last stage of a D; `D<D>_h<k>.npz` an earlier stage with p1's harmonics up to k free and
those above held. `<state>.jsonl` holds Delta, A, |F| and the released harmonics; `points.jsonl` every outer step.

| folder | solution |
|---|---|
| known | the first |
| second_walk | the second |
| third | the third |
| fourth_walk, fourth_walk2 | the fourth |
| fifth_walk | the fifth |
| sixth_start, sixth_walk | the sixth |
| seventh_walk | the seventh |
