# I1203-mm5/ecker: my γ against Ecker et al.'s published γ at D 3.05 to 3.3, and the grid CSV's columns

Machine: mm5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1203. Script `../followon/grid_csv.py` (writes `../grid/grid_gamma.csv`), `../followon/ecker_noise.py`.
Run 2026-12-05 22:45 UTC by the clock; the outputs are in this folder (`grid_csv.txt`, `ecker_noise.txt`). `grid_csv.txt` and `grid_csv_mutate_*.txt` were rerun 2026-12-06 00:37 UTC with D 3.0625 added (the other ten rows are identical to the 22:45 file's); the ecker_noise files are from 22:45.

## Source of their values

Ecker et al., arXiv:2602.10185. Repository github.com/EckerChristian/CriticalSpacetimeCrystal at commit f002d0af1680abb967e694a121cb2a8de2984b5d, read only (the scripts read its text files and `.git/HEAD`; nothing of it is run).
- `complete_data/GammaList.dat`: 126 rows (D, γ) from D 3.1 to 5.5, sha256 fd1c799fb76b94605a03b153e34e3bd4539396d0cc24fbc18a5126b88127fd37. D 3.1 is its first row.
- `complete_data/FortranData/dim<D>/512/gam.out`: at D 3.3, 3.2, 3.1 it equals the GammaList row to the last digit (checked by the script). `shoot_inner.par` there says ny 1024, doubled modes: 512 modes.
- Run parameters (`shoot_inner.par`): D 3.1 to 3.155, xleft 1e-4, xmid 0.03 to 0.05, eps 1e-6 (1e-8 at D 3.125), nleft 7500, nright 6500. From D 3.2 on, xleft 1e-3, xmid 0.1, eps 1e-8, nleft = nright = 4000.
- The repository holds no γ below D 3.1 (no GammaList row, no `dim3.0*` gam.out). So there is none at D 3.075 or 3.0625. At D 3.05 only the paper's text gives γ, as 0.16 (two digits, rounding ±0.005;
  Sections 8.2 and 8.3, as recorded in the code repository's `hp/data/published_lowD_limits.json`, key EEGJ2026_D3.05; I did not re-read the paper for this).

## Mine minus theirs (M′ 128, γ(mine) − γ(Ecker), 512 modes)

| D | mine (M′ 128) | Ecker | difference | relative | M′ 128 − M′ 96 in my γ |
|---|---|---|---|---|---|
| 3.3 | 0.2807121929360331 | 0.2807136672413638 | −1.4743e-06 | −5.25e-06 | −1.709e-10 |
| 3.2 | 0.24860471346339033 | 0.2486065502832686 | −1.8368e-06 | −7.39e-06 | −5.116e-09 |
| 3.1 | 0.20046547669361078 | 0.2005723277066773 | −1.0685e-04 | −5.33e-04 | +8.779e-10 |
| 3.075 | 0.1836804058342136 | none published | | | −1.353e-08 |
| 3.0625 | 0.1740413052080815 | none published | | | +3.962e-09 |
| 3.05 | 0.16326077108107578 | 0.16 (text, two digits) | +3.26e-03 | +2.04e-02 | −6.568e-09 |

The M′ change is a resolution change by one method, not a bound. It is 8.6e3 (D 3.3), 3.6e2 (3.2) and 1.2e5 (3.1) times smaller than the difference, so the difference is not my M′ change.
The difference is negative at the three D where it is resolved. At D 3.05 the text's 0.16 cannot resolve it (my γ lies 3.26e-03 above, inside the ±0.005 rounding).

## Does the difference grow toward D 3?

Between D 3.3 and 3.2 it grows 1.25 times (relative 1.4 times). Between D 3.2 and 3.1 it grows 58 times (relative 72 times). At D 3.05 there is nothing to compare; at D 3.075 and 3.0625 their γ does not exist.
So where both are published, the difference grows toward D 3, with a jump between 3.2 and 3.1. Two things on their side:
1. Their run parameters change between D 3.2 and 3.1 (xleft 1e-3 to 1e-4, xmid 0.1 to 0.03 to 0.05, eps 1e-8 to 1e-6, nleft/nright 4000 to 7500/6500). The jump coincides with that change. I did not test whether it causes the jump.
2. Their list is scattered near D 3.1 (`ecker_noise.txt`: each interior point against a cubic through its four neighbours, residual divided by the amplification of the neighbours' own scatter):
   rms 3.76e-05 over D 3.101 to 3.110 (7 points, max 7.5e-05), 6.3e-06 over 3.110 to 3.120, 1.2e-06 over 3.120 to 3.134. The D 3.1 point, the first, lies +5.74e-05 above the cubic extrapolated from the next four points.
   So about half of my −1.07e-04 at D 3.1 may be their point's own scatter. This is evidence about their list's smoothness. It does not say which of the two values is right, and it is not a proof that the difference is smaller.

`ecker_noise.py --selftest` (planted truth, same code path) passes (`ecker_noise_selftest.txt`); `--mutate=linear` fails it (smooth-curve residual 2.79e-05 against the bar 1e-8) and `--mutate=nodetect` fails it (the planted +1e-4 comes back as −2e-10), each with rc 1 and no traceback
(`ecker_noise_selftest_mutate_*.txt`).

## Superseded wording

The as-run `../D3.1/accept/score.txt` (and D 3.2, D 3.3) prints the Ecker difference as "(information; …)". t5's later order made the comparison a CSV column and this table; this file supersedes that wording.

## `../grid/grid_gamma.csv`

12 rows: D 3.05, 3.0625, 3.075, 3.1, 3.2, 3.3, each at M′ 96 and 128, D_m roots, read from the verdict rows of `<D folder>/step2/root_m96.jsonl` and `step3/root_m128.jsonl`.

| column | meaning |
|---|---|
| D, Mprime | the D and the τ-map's M′ (96 or 128) |
| lam, gamma | the D_m root λ and γ = 1/λ, as written in the verdict row (full repr) |
| lam_change, gamma_change | the M′ 128 row's value minus the M′ 96 row's at the same D; blank on M′ 96 rows. A resolution change by one method, not a bound |
| pivot_ratio | the smallest D_m pivot ratio (smallest LU pivot over the largest) over all evaluations of that root's bracket search (the verdict row's `min_pivot_ratio`). It is smallest beside the root. Bar 1e-20 |
| source | the verdict row's file, relative to the raw repository's root |
| ecker_gamma | Ecker et al.'s γ (512 modes) where published; at D 3.05 the text's two digits |
| ecker_diff | gamma − ecker_gamma, blank where none is published |
| ecker_basis, ecker_source | what the Ecker value is (modes, or two digits with its rounding) and where it comes from |

Checks, each with a mutation that fails (`grid_csv_mutate_*.txt`, each rc 1, a FAIL line for the intended reason, no traceback): `gamma` (γ off 1/λ by 1e-9), `signchanges` (two sign changes at D 3.05 M′ 128),
`ecker` (gam.out differs from GammaList at D 3.1), `ecker_commit` (another commit expected), `change` (a written lam_change off by 1e-9). The script also fails on a missing file, a pivot ratio below 1e-20, and a D or M′ that is not the folder's.
