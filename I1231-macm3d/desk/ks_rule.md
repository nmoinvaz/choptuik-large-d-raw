# ks by t5's rule (written 2026-12-10, before any run)
ks_new = ks + ceil(ln(1e-32 / tail_h) / ln(ratio_h)), rounded up to a multiple of 20, at most 400. tail_h, ratio_h, ks: I1231-macm3c fail_tails.jsonl (checkpoints).

| D | M | ks now | tail_h | ratio_h | rule | rounded | ks used |
|---|---|---|---|---|---|---|---|
| 5.25 | 128 | 200 | 4.7e-13 | 0.860 | 501 | 520 | 400 |
| 4.25 | 128 | 200 | 1.0e-23 | 0.779 | 283 | 300 | 300 |
| 5.5 | 128 | 200 | 5.7e-12 | 0.878 | 568 | 580 | 400 |
| 5.75 | 128 | 200 | 5.6e-16 | 0.851 | 440 | 440 | 400 |
| 3.72 | 192 | 250 | 6.2e-11 | 0.888 | 673 | 680 | 400 |
| 3.74 | 192 | 250 | 3.2e-11 | 0.889 | 673 | 680 | 400 |
| 3.75 | 192 | 250 | 4.6e-11 | 0.893 | 691 | 700 | 400 |
| 3.76 | 192 | 250 | 8.3e-11 | 0.906 | 762 | 780 | 400 |
| 3.78 | 192 | 250 | 5.1e-11 | 0.897 | 709 | 720 | 400 |
| 3.8 | 192 | 250 | 1.5e-11 | 0.891 | 671 | 680 | 400 |

D 4.75 M 128 is skipped (done by dh170 at ks 400). Commands: the original ones plus --ks and (M 128) --jac=dd and --it_max=25; M 192 keeps its
default --it_max (14 calls per process; a resumed solve starts a new count).
