# Result table (made by bench_table.py from the files of this folder)

L = PR #1297's head bfc3be1e (lean); Lf = the L build with `HP_COLS_FORM=fieldtilt` (main's dispatch, 37da2258's form); P = c898bc3b. L against P is lean plus every crate and hp change since c898bc3b, and is reported, not judged (t5's m427). One tilted Newton step on W37, 6 threads, `--match out --plan stored`. TB = the kernel's Thermal Budget (unit not verified), read back from the unified log; "cap" is 65,000, where the kernel stops logging.

| run | start UTC | call s | Jacobian s | LU s | user s | instr | cycles | IPC | GHz | load med | load mean | load max | share >9 | TB +0 s | TB +120 s | TB median in run | mA |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L_1 | 12-17 06:09 | 4,949.2 | 4,929.9 | 2.3 | 29,442 | 1.342e+14 | 5.286e+13 | 2.539 | 1.795 | 7.96 | 7.99 | 12.0 | 7% | cap | 13,800 | 6,978 | -16 |

| run | max resident GB | F before | F after | commit recorded | HP_COLS_FORM recorded |
|---|---|---|---|---|---|
| L_1 | 1.89 | 9.176e-28 | 4.169e-28 | bfc3be1ea | '' |

Each form's pair, validity bar (1): the two calls within 2% of each other.

| form | calls s | (max - min) / mean | max / min - 1 | within 2% |
|---|---|---|---|---|

Form means and signed percent of time (the second over the first, minus one):

| form | mean call s | mean Jacobian s | instr | cycles | IPC |
|---|---|---|---|---|---|

| mean ratio, minus one | time | instructions | cycles | IPC |
|---|---|---|---|---|

Compares, bar (4) (`bench_step.py compare`, each with its one-ulp control):


Build of L: 11.1 min, peak sampled tree RSS 8.98 GB.
