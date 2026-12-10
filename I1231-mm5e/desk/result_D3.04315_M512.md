# desk/result_D3.04315_M512: D 3.04315 at M 512 on the tilted chart, against the predictions of pred_D3.04315_M512.md

Run 2026-12-10 18:43:12 to 21:11:47 UTC (`out/pilot_D3.043150_M512.{log,json,jsonl,npz}`), main 8e42ee38a, 10 threads, rc 0.
Stop: the residual floor (|F| 1.1e-27 -> 2.2e-28, below accept, cut by less than 10), converged True.

Delta(512) = 2.4315907417830865812401971513695225469984301549489 (|F| 2.21e-28, the solver's own value; the pilot's
decimal string, hi + lo).

| call | |F| after | max abs dz | lam | wall |
|---|---|---|---|---|
| start (seed) | 1.78e-06 | | | 32 s |
| 1 | 3.48e-12 | 8.9e-3 | 1 | 2207 s |
| 2 | 2.43e-21 | 2.4e-9 | 1 | 2175 s |
| 3 | 1.09e-27 | 3.6e-17 | 1 | 2204 s |
| 4 | 2.21e-28 | 1.6e-25 | 1 | 2.2 ks |

Every call had lam 1: no line-search cut and no pivot collapse.

| prediction | result | verdict |
|---|---|---|
| start |F| 2e-6 (5e-7 to 2e-5) | 1.78e-6 | hit |
| 4 calls (3 to 5) | 4 | hit |
| |F| after call 1: 1e-11 (1e-12 to 1e-9) | 3.48e-12 | hit |
| 25 percent chance of a pivot collapse | none | not fired |
| wall per call 6.5 ks (5 to 9 ks) | 2.2 ks | miss, 3x below the range |
| whole run about 7.3 h | 2.48 h (8915 s) | miss |
| peak RSS 5.7 GB (5 to 8) | 6.51 GB (the pilot's peak_rss_mb 6508; the sampler's 6.35 GB of the process) | in range |
| cpu 900 to 1000 percent | about 1000 percent | hit |
| Delta(512) - Delta(384) -8.8e-13 (-6e-13 to -1.4e-12) | -9.044e-13 | hit |

Delta(384) is dh610's tilted 2.43159074178399095079; the dd table's M 384 row (2.4315907417839931) gives -9.066e-13.
Both are changes between resolution levels, not error bars. M 320 -> 384 was -1.008e-10, so the ratio is 1/111,
the same as the x-chart neighbours' 1/113 to 1/118.

Wall per call missed because I scaled the M 384 call (2.55 ks) by a Jacobian growth taken from the lifts on the plain
chart (2.25x); the tilted chart's replan gave 1384 steps in xi against 1512 at M 384 (the converged state's own plan
1051), and the call time stayed at the M 384 value.
