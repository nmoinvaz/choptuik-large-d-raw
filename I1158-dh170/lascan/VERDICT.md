# I1158-dh170/lascan verdict: check_la_sites.py scans every module by discovery

Branch `wip/i1158-lascan` = bf9abc0b, three commits on origin/main 3811b472 (main has not moved; `git merge-tree` clean).
Worktree `~/Source/choptuik-1158ls`. Run on dh170 (Linux x86-64, python 3.14.10, numpy 2.5.4, python-flint 0.9.0), 4 Dec 2026,
`nice -n 10`, `OPENBLAS_NUM_THREADS=1`. Criteria are in `README.md`, written before the scanner was changed. Report = #1158's newest
comment (7401225349).

## Verdict against the criteria

| # | criterion | result |
|---|---|---|
| 1 | discovery, not a list | `discover()` walks `solver/proof` (209 files, all depths) and adds the scripts of `step5_inventory.STEPS` and their imports; la.py and detla.py are the only skips. A control compares the scanned set with the files on disk |
| 2 | planted `np.linalg.inv` in a new, unlisted file fires | the old scanner exits 0 on the scratch tree with the plant, the new one exits 1 (`plant/old_vs_new.txt`); `--selftest` plants it in a new top-level file, a new subdirectory and a step 5 script outside the root, each fires |
| 3 | every site routed or exempted with a reason | 795 sites, 795 exempt, 0 left; five float64 LAPACK calls in three scripts routed (below); no directory-wide key |
| 4 | no stale exemption | 0 stale |
| 5 | numpy mode keeps the old bytes, put-back is reported | `route/cmp_np.txt`, `route/lc/cmp_lc.txt`: 0 differing leaves and equal output text in numpy mode; five put-back controls fire in `--selftest` |
| 6 | scanner and selftest exit 0 | both exit 0 |
| 7 | numbers and links as on main | `check_numbers.py --selftest` 2417 of 2417 and 4 of 4 mutations, `check_links.py` 1289 links 0 broken, both identical to `checks/*_before.txt`; `la.py --selftest` PASS; `wrap_prose.py` 32 lines over 120 (no .md changed) |
| 8 | nothing under `solver/proof/data` or `logs` changed | `git diff 3811b472 HEAD --stat` lists 7 .py files; none of the stored JSON, log or .out files is changed |

## What was found

`found/categories.txt`, `found/sites_by_file.tsv` (file, function, kind, line, snippet, group of each of the 795 sites):

| group | sites | files |
|---|---|---|
| A in the claim of #1159 (precedent exemptions, unchanged) | 107 | 16 (of the 29) |
| B ball transcendental, power or version string, in a script that writes a stored certificate output, outside the closure of ENTRIES | 120 | 17 |
| C float64 or libm value that feeds a stored output | 9 | 3 |
| D review scripts | 238 | 40 |
| E double-precision checks, prints, plots, harnesses | 253 | 29 |
| F instruments (probes, audits, tracers, diagnostics) | 68 | 4 |

Routed through la.py (they fed a stored certificate output): `b5_bounds.py` `perron` (`np.linalg.eig`) and `run`
(`np.linalg.solve`), `b7_ift.py` `krawczyk` (`np.linalg.inv`), `b8m_lc.py` `contraction_check` (`np.linalg.eigvals`,
`np.linalg.solve`). `la.spectral_radius` is new (flint mode: detla's Perron value; numpy mode: the old expression).

Measured effect of the routing in flint mode (A = main's script, C = the branch's; `route/cmp_json.txt`, `route/lc/cmp_lc.txt`):

| output | leaves | differ A vs C | largest relative difference | stored file vs A | stored file vs C |
|---|---|---|---|---|---|
| `b5_bounds.py --kappa=0.3 --Z=0.0085` JSON | 133 | 42 | 1.06e-15 | 40 differ (7.06e-16) | 54 differ (7.57e-16) |
| `b7_ift.py` JSON | 1024 | 2 | 1.27e-16 | 0 differ | 2 differ (1.27e-16) |
| `b8m_lc.py` contraction check (rho, theta, 40 weights) | 42 | 27 | 6.85e-15 (rho 4.72e-16, theta 1.51e-16) | not stored | not stored |

The printed text of `b5_bounds` and `b7_ift` is identical between A and C. None of the stored files was regenerated.

## Decisions for t5

1. **Group B is exempted, not routed, which departs from the order's rule** ("route through la.py only if it feeds a stored
   certificate output"). Its 120 sites feed stored outputs of scripts no ENTRY runs: 72 are `.exp` (56), `.sin` (11), `.cos` (5),
   which la.py has for balls; 48 are not (`.log` 10, `.gamma` 8, `float **` 7, `.sinh` 6, `ball **` 5, `.digamma` 4, `.asin` 3,
   `.lgamma` 2, `__import__` 2, `.zeta` 1). The precedent exemptions (#1164) say the same for sites outside the closure: the enclosure
   is valid on each platform, its last digits are not the same (`flint_probe.py --tiny`). The audit's last-digit differences in
   `entire_cert_omega_real.json` and `b8m_lc_K4.log` belong here. t5 decides whether to route the 72.
2. Three libm constants that are stored (`b5_bounds` cos(0.3) twice, `b7_ift` log(C7)) are exempted, not routed: la.py has no float64
   cos or log. `libm/libm_check.txt`: each equals the correctly rounded value (mpmath, 60 digits) and the stored number; a cos one
   ulp below changes the stored number, one ulp above does not (the division absorbs it).
3. `float(r0) ** 2` became `float(r0) * float(r0)` in `certify_M1.py` and `residual_poly.py`. `route/J_check.txt`: pow and product
   agree at all 7 values tried and J is unchanged (79 at r0 = 0.1). Not shown: a platform where pow differs. The decimal 0.1 gives
   J = 80 in exact arithmetic; the code's J = 79 is the double-precision value, unchanged.
4. Stored `b5_bounds_k0.3_Z0.0085.json`, `b7_ift.json` and `b8m_lc_K4.log/.out` are not regenerated; a regeneration moves 54 of 133,
   2 of 1024 and 25 of 40 weights by at most 1e-15 relative.

## Mistakes, no criterion changed

- First routing put-back control used `DETLA_LA_OFF=perron,solve`; that knob also sends `lemma6_sector`'s `la.perron_vector` to numpy,
  so the control tree differed from main's. Redone with `DETLA_LA=numpy` on both trees; the first version is
  `route/first_version_off_knob/`.
- First `libm_check.py` assumed a cos one ulp above would also change the stored number; it does not (`libm/libm_check_first_version.txt`
  shows the two failing controls). The control is now the neighbour below; the neighbour above is printed as a measurement.
- The selftest still called `closure(ENTRIES)` after the rewrite; found on the first run, replaced by `discover()`.
- `route/lc/lc_check.py` needed `sys.path.insert(0, os.getcwd())`; its first run was an import error, not a result.
- Two runs of the same `b5_bounds.py` differ in the `time` key; `cmp_json.py` skips it.

## What this does not show

- The exemption reasons were read from the code, not run on another platform. A claim that a site is "NOT bit-identical" is a
  statement about where the claim of #1159 stops, not a measured difference.
- The routing was run on x86-64 Linux only. Arm64 and Windows were not run.
- Group D and F files were not run.
- The scan reads `solver/proof` and the step 5 commands. Python outside them that feeds a stored output would not be seen (all 17 step 5
  scripts are in `solver/proof` today).
- The scanner cannot see a `**` between two plain names, the builtin `abs` of a complex, or a ball method reached through a wrapper.

## Files

```
I1158-dh170/lascan/
├── README.md VERDICT.md                  criteria (written first), this file
├── checks/                               check_numbers, check_links before and after; la selftest; wrap_prose; main's scanner output
├── plant/old_vs_new.txt                  old and new scanner on the same scratch tree with and without a planted inverse
├── found/                                categories.py, categories.txt, sites_by_file.tsv
├── route/                                run_route.sh, cmp_json.py, cmp_json.txt, cmp_np.txt, J_check.py/.txt, bb_*, ift_*, first_version_off_knob/
│   └── lc/                               lc_check.py, cmp_lc.py/.txt, the runs in again/
└── libm/                                 libm_check.py/.txt and its first version
```
