# I1302-dh610/stage7: the stretched-grid walk on from W160 with a node nearer the horizon, W162-W198

Machine: dh610 (Fedora 45, i7-12700, 20 threads). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1302
Written and pushed before any run of `stage7.sh`, but after the tests of "What the tests showed".

Code: branch `wip/i1302-s7run` (worktree `~/Source/t5-1302s7`): stage 6's code dd5b8094 plus `series_tail.py`, `last_node.py` and
`walk_s3.py`'s bar P5. Kernel: `~/Source/venv-prab-L`, the walk's. Every run at nice 10, on cores 2-19 while #1236 builds.

## Why

Stage 6 stopped at W162 (D 3.00584375): three Newton calls left |F| at 1.08e-2. The residual sits in one block, the last stretch
of the layout from x = 0.9875 to the horizon, at the angles j 206-216 of 384, where the time grid is stretched most
(g' 0.42 to 0.44). It alternates in sign from one angle to the next.

That stretch is one power series in 1 - x with 251 terms, and it runs out of terms. The largest of its last three terms at x = 0.9875
(`series_tail.py`; the fields are of order 1 to 9):

| point | M' 256 | M' 320 | M' 384 |
|---|---|---|---|
| W126 | | 6.3e-22 | |
| W150 | 3.6e-31 | 3.0e-18 | 5.3e-11 |
| W152 | | | 1.4e-10 |
| W156 | | | 4.0e-10 |
| W158 | | | 3.1e-9 |
| W160 | | | 1.6e-8 |

A finer grid carries higher harmonics across the whole stretch at once, so M' 384 made it worse, and M' 512 would be worse again. Nothing in
stage 6's bars saw it: Newton solves the truncated equations to 1e-27.

## What the tests showed (before this page; `tests/`)

W162's starts, |F| before any Newton call (`tests/`):

| layout | parabola from W160, W158, W156 | secant | steps |
|---|---|---|---|
| stage 6, 21 nodes, last 0.9875 | 1.67 | 1.32e-3 | 5253 |
| a 22nd node at 0.992 | 5.46e-5 | 1.32e-3 | 5631 |
| a 22nd node at 0.99375 | 5.46e-5 | 1.32e-3 | 5840 |

The two places give the same starts, so the cheaper one, x = 0.992, is used (+7% steps). On the new nodes the stored W156, W158 and
W160 have |F| 2.1e-10, 1.4e-9 and 1.0e-8, about as much as the largest of their last three terms (4.0e-10, 3.1e-9, 1.6e-8) or half of it: they solve the truncated equations, and miss the
full ones by that much. So W160 is solved again as the seed, and its change in Delta says what the rows W152 to W160 are worth.

## Steps (`stage7.sh`, unit `i1302-s7`)

1. The inputs match `SHA256SUMS`; `walk_s3.py --selftest` exits 0, its controls `lead`, `p3` and `tail` each exit 1.
2. `series_tail.py` refuses W160's stage 6 state (exit 1) and passes W126's M' 320 one (exit 0); `--mutate reach` on it exits 1.
   (The first start, 14:23 UTC, named W150's M' 320 state here and stopped: its last term, 3.0e-18, is above the bar 1e-20.)
3. `last_node.py --x 0.992` on W160, W158 and W156; its control `shift` exits 1.
4. The seed: W160 solved again on the 22 nodes. Bars: P1, P2 and P5 of `walk_s3.py`.
5. The walk: `--seed_k 189 --stride 2 --M 384 --k_end 151 --lead 1 --p3 5e-7 --start_max 5e-3`, W162 to W198, one point at a time.
6. An M' check at W198 with M' 320 and 512, on the same nodes.

## Forecasts (written before the run)

| quantity | forecast | range | basis |
|---|---|---|---|
| W160's Delta, new less old | below 1e-10 in size | up to 2e-9 | the old layout's residual on the new nodes is 1.0e-8, at a few angles and high harmonics |
| Newton calls of the seed | 1 | 1 or 2 | it starts at |F| 1e-8 |
| W162's start | the parabola | | the tests |
| Newton calls a point | 1 | 1 or 2 | stage 5 |
| P5 at W198 | 1e-44 | 1e-55 to 1e-35 | 3e-57 at W160, growing 5 times a point as in stage 6 |
| Delta at W198 | 1.97284 | +- 1e-4 | stage 6's |
| time a point | 7,000 s | 5,500 to 12,000 s | 5,160 s a call in stage 6 for 7% fewer steps, on a shared machine |
