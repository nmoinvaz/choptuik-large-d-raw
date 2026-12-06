# I1222-dh170/smoke_d300_long: D 300 check of release_ls --nk_long 1 (the GCR run past its usual stop)

Machine dh170. Issue https://github.com/nmoinvaz/choptuik-large-d/issues/1222. Code `wip/i1222` a0a2bfeb (on 7524ce1c).

`long_smoke.sh` runs `form_s.py release_ls` from the D 300 h23 state (I1098-mm5/kfree300, `--harm 25,27 --joint 1`, the
flags of `smoke_d300/nk2_new`) three times: `lg_default` (no new flag), `lg_long` (`--nk_long 1 --nk_max 12`, the update
test off) and `lg_ctl` (`--nk_long 1 --nk_max 12 --nk_step_tol 1e-12`, the usual update test back). `check_smoke.py .`
(run from this folder, numpy of the 1058b venv) compares them with `smoke_d300/nk2_new`: 13 PASS, 0 FAIL
(`check_smoke.out`).

- The default run equals nk2_new's pending dDelta (1.0420840462305335e-19) and its saved state array for array.
- The long run's product 2 equals it, its last product (12) equals the record's `dDelta_full`, no preconditioner is formed
  again after the 12 products, and the step is logged and not taken.
- The control stops at 2 products, with the long run's first two products bit for bit.
- Control that can fail: `--nk_step_tol 1e-12` (the ctl run) must stop at 2 products and does; the long run, without it,
  does not.

What the long run shows at D 300 (the settle rule of Amendment 2 applied by `check_1222b.settle` to its 12 products):

| products | pending dDelta | \|r\|/\|b\| | relative update |
|---|---|---|---|
| 1 | 1.0421e-19 | 2.6e-15 | 1 |
| 2 | 1.0421e-19 | 8.76e-33 (the floor, as in every sequential solve at D 10000: 1e-33 to 1e-32) | 6.2e-15 |
| 3 to 6 | 1.0421e-19 | 8.76e-33 | 6e-34, 6e-58, 2e-46, 2e-31 |
| 7 | 1.0421e-19 | 8.76e-33 | 5e-10 |
| 8 to 12 | 2.2e-10, -1.6e11, -3.4e30, 4.6e52, -1.9e70 | 8.76e-33 | 1, 1, 1, 1, inf |

The rule settles at product 6 on the nk2_new value and then the iterate leaves it: past the residual floor the products
fit noise, and the step grows without bound. `lg_long0_killed/` is the same run before the code ended the release after
the step (the first version went on to trial steps; killed, its products are the ones above).
