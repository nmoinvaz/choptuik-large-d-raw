# fail_tails on the six M 192 checkpoints at ks 400 (as saved by the stopped lifts), fail_tails_ks400.jsonl

| D | max F | block of max F | tail_c | tail_h | ratio_h | reading | tail_h at ks 250 | ratio_h at ks 250 | t5's ks rule from these (ks 400 + ...) |
|---|---|---|---|---|---|---|---|---|---|
| 3.72 | 2.3e-11 | 13/13 (last) | 1.2e-23 | 2.8e-11 | 0.931 | horizon | 6.2e-11 | 0.888 | 1087 |
| 3.74 | 5.1e-12 | 13/13 (last) | 9.1e-25 | 4.3e-12 | 0.931 | horizon | 3.2e-11 | 0.889 | 1062 |
| 3.75 | 2.0e-11 | 13/13 (last) | 2.7e-23 | 3.0e-12 | 0.928 | horizon | 4.6e-11 | 0.893 | 1034 |
| 3.76 | 2.6e-11 | 13/13 (last) | 3.1e-23 | 7.1e-12 | 0.924 | horizon | 8.3e-11 | 0.906 | 1010 |
| 3.78 | 2.5e-11 | 13/13 (last) | 3.8e-26 | 2.0e-12 | 0.919 | other | 5.1e-11 | 0.897 | 951 |
| 3.8 | 6.4e-12 | 13/13 (last) | 4.5e-28 | 4.7e-12 | 0.928 | horizon | 1.5e-11 | 0.891 | 1038 |

Reading: five of six read horizon, D 3.78 reads other (tail_h 2.0e-12 is just under 0.1 max F = 2.5e-12; its whole |F| is still in the last block).
In every point the last block (13 of 0-13) holds max |F| = F_last_block; the first block is at 1e-20 and the middle blocks at 1e-22 or lower.
The prediction (desk/pred_fail_tails_ks400.md: all other, tail_h 1e-17 to 1e-21) failed: tail_h fell only 2x to 15x from ks 250 to ks 400, not 1e7x,
and ratio_h over the last 50 orders is 0.92-0.93, against 0.89-0.91 at ks 250. I do not know why the horizon terms fall slower; not investigated.
Per t5's order, a point reading horizon: report and wait. The --jac=f64hg pilot is not started.
