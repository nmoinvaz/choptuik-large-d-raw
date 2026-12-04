# #1183: regenerated outputs that differ with no float64 cause

Run on the t5 sprite (x86 Linux), 2026-12-04 21:46–22:12 UTC (`date -u`), main at `45d14282`. Nothing committed, pushed or posted.
Code changes are uncommitted in `~/w1183` (4 files, `~/out1183/w1183_changes.diff`). Everything else is in `~/out1183`.

## Answers

| item | answer |
|---|---|
| 1. `noise_shift` in K 20 and 21 | **Not a code change, not a random draw.** The committed files were made on the Mac. The `project` stage's three-node `np.polyfit` + `np.roots` rounds differently on the Mac, on win2 and on x86 Linux (and between OpenBLAS kernels on one x86 machine), by 1–4 ulp(1). The leaf is a difference of two numbers near 1 (shift 4e-10), so 1 ulp = 2.2e-16 = 5e-7 relative. The line is `planted_k20.py:720-721` (K 21: `planted_k21.py:724-725`, K 19: `planted_k19.py:909-910`). |
| 1. the other differing leaves | `np.linalg.lstsq` at `planted_plants.py:135` (ring `sigma_rel`, `tau_rel`: 24 leaves, up to 8e-12), the 3-point `np.polyfit`/`np.roots` sites (`truth`, `G`), `np.polyfit` over k at `planted_k20.py:677` (`trend_*`), and `abs()` of a complex number, i.e. libm `hypot` (`ratiolaw_d2`, 1 ulp). With the three kinds of fit done exactly (mpmath), two OpenBLAS kernels agree on **0 of 2671 (K 20) and 0 of 2597 (K 21)** leaves, against 60 and 62 with numpy's routines. |
| 2. matter fits | `nice -n 10 python3 sigdss_etac.py 0.195` and `nice -n 10 python3 ell_fit.py l1_kc23r 5,6 3`, both from `solver/matter/`. Both written into the docstrings and the notes, run as written, numbers printed (below). Neither stored file reproduces to the last digit by any command tried; the residual differences are float64 (lstsq) and the `least_squares` stopping rule. |
| 3. K 19 counts | The docstring's command omits `--nodes scan41J1250`, the mode the stored K 19 files were made in. Without it `converge` and `real` take the 960-bit branch: −733 numbers in the checks (4145 → 3412) and 3 records appended (+4730 numbers in the jsonl, 82361 → 87091). With `--nodes scan41J1250` the jsonl is byte-identical and the checks have the same structure. |

## Setup

| | |
|---|---|
| machine | Linux 6.12 x86-64, AMD EPYC, OpenBLAS 0.3.34.106.0 picks core `Haswell` (`OPENBLAS_VERBOSE=2`) |
| packages | `~/venv`: Python 3.14.4, numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0, python-flint 0.9.0 (the `requirements.txt` pins; win2's venv has the same numpy and scipy) |
| code | `git archive HEAD` (45d14282) into a fresh tree per run (`~/out1183/tree*`); `~/w1183` is not used for regenerating, so its tracked data files stay as committed |
| win2's base | main `906de79c`; `git diff --stat 906de79c HEAD` touches 6 files, none under `solver/` |
| run cost | K 19 chain 98 s, K 20 58 s, K 21 63 s (`awk` over `treeS/stage_out/chain_k*.log`); no stage needed trimming |
| limits kept | ≤ 4 processes at once, all under `nice -n 10`, every run under 2 min; 6 GitHub API calls |

Chains: `~/out1183/chain.sh TREE K` runs the stages `converge plants real ring calib recomplete project combine table` in the order of the
docstring (`seq.sh TREE 19 20 21` for the three Ks in one tree = `treeS`; `treeT` = K 20 alone; `treeN`, `treeSB` = K 20, 21 with
`OPENBLAS_CORETYPE=Nehalem` and `Sandybridge`). All stages exit 0 except K 19 `converge` (see item 3).

## 1. `noise_shift` in K 20 and K 21

### 1.1 Linux against the committed file and win2

Differing leaves, committed file against the rerun (`cmp_json.py COMMITTED RERUN`; the text-number rule is win2's `outdiff.py`, copied as `outdiff_files.py`):

| | numeric leaves | differ, Linux | differ, win2 (`outdiff_run6_planted.json`) | text numbers, Linux | max relative, Linux | max relative, win2 |
|---|---|---|---|---|---|---|
| K 20 | 2671 | 65 | 59 | 3735 (differ 65) | 2.135210040611695e-06 | 2.135210040611695e-06 |
| K 21 | 2597 | 72 | 67 | 3712 (differ 72) | 7.01520217695754e-07 | 7.01520217695754e-07 |

The largest relative difference is equal to 16 digits on Linux and win2, so the largest leaf (a `noise_shift`) is the same number on both.
The issue quotes win2's `K20 project/noise_shift[0]` = -4.1596681654709755e-10; Linux gives the same, bit for bit.

win2's regenerated JSON files are not in `I1175-win2/` (only stdout, the audit logs and `outdiff_*.json`). win2's `table` stage prints the first
20000 characters of the checks, which reach 38 of the 65 differing leaves (K 20) and 44 of 72 (K 21). Leaf by leaf on those
(`leafmap.py K`, tables in `leafmap_k20.md`, `leafmap_k21.md`, from `threeway.py`):

| leaves visible in win2's stdout | K 20 | K 21 | what they are |
|---|---|---|---|
| Linux = win2, both ≠ committed | 7 | 11 | `truth` of ring completions (1–2 ulp) |
| win2 = committed, Linux ≠ both | 6 | 5 | `converge/ratiolaw_d2` (1 ulp; 5 in each K) and, in K 20, one `truth` |
| all three differ | 25 | 28 | ring `sigma20_rel`, `tau20_rel`, `C19-ARC … truth` (K 21: `C20-ARC`) |
| not visible (past 20000 characters) | 27 | 28 | `noise_shift`, `trend_*`, `G_minima` |

The "win2 = committed" leaves are exactly the 6 and 5 by which Linux's count exceeds win2's (65 − 6 = 59, 72 − 5 = 67). So Linux equals win2
on the leaves it shows, apart from the last digits of the ring `*_rel` leaves, where all three platforms differ from each other.

### 1.2 `noise_shift` leaf by leaf

`project/noise_shift` = [min, max] over 20 seeds of (root − arg_k). Both root and arg_k are floats near 1, so each value is an integer
multiple of 2^-52 = 2.220e-16. Units below are that quantum (`noise_table.py`, output `noise_table.out`; values in `results/checks_k2?_*.json`).

| K 20 source | min | max | min / 2^-52 | max / 2^-52 |
|---|---|---|---|---|
| committed (Mac, 2026-10-31) | -4.1596770472551725e-10 | 2.988496117239947e-10 | -1873352 | 1345899 |
| Linux, default kernel (Haswell) = win2 (min) | -4.1596681654709755e-10 | 2.9884983376859964e-10 | -1873348 | 1345900 |
| Linux, `OPENBLAS_CORETYPE=Nehalem` or `Sandybridge` | -4.159672606363074e-10 | 2.988496117239947e-10 | -1873350 | 1345899 |
| exact 3-node fit and root (mpmath 60 digits), rounded once | -4.159670385917025e-10 | 2.9885005581320456e-10 | -1873349 | 1345901 |

| K 21 source | min | max | min / 2^-52 | max / 2^-52 |
|---|---|---|---|---|
| committed (Mac, 2026-11-02) | -9.874234763174172e-10 | 9.49556877571922e-10 | -4446960 | 4276424 |
| Linux, default kernel (Haswell) | -9.874232542728123e-10 | 9.495575437057369e-10 | -4446959 | 4276427 |
| Linux, Nehalem or Sandybridge | -9.874234763174172e-10 | 9.49557099616527e-10 | -4446960 | 4276425 |
| exact (mpmath) | -9.874230322282074e-10 | 9.495575437057369e-10 | -4446958 | 4276427 |

Reading: the committed value is 3 quanta from exact at K 20 min and 2 at K 20 max. Non-FMA x86 kernels reproduce one of the two committed ends
at each K (K 20 max, K 21 min), no kernel both. The platform spread is 4 quanta = 8.9e-16 (K 20 min), against a value of 4.16e-10.

### 1.3 Leaves by category and the line that moves each

Differing leaves, `categorize.py A B` (count, largest relative difference):

| category | committed vs Linux K 20 | Haswell vs Nehalem K 20 | committed vs Linux K 21 | Haswell vs Nehalem K 21 | line |
|---|---|---|---|---|---|
| `project/noise_shift` | 2, 2.1e-06 | 2, 1.1e-06 | 2, 7.0e-07 | 2, 4.7e-07 | `planted_k20.py:720-721`, `planted_k21.py:724-725` |
| ring `sigma*_rel`, `tau*_rel` (C-ARC) | 24, 8.2e-12 | 24, 8.3e-12 | 24, 4.9e-12 | 24, 2.9e-12 | `planted_plants.py:135` (`np.linalg.lstsq` in `Laplace.fit`) |
| ring `truth` | 18, 4.4e-16 | 20, 6.7e-16 | 24, 4.4e-16 | 25, 6.7e-16 | `planted_post.py:55-56`, `planted_plants.py:300-301`, `planted_k14.py:511-512` |
| `combine/G_minima` | 14, 4.4e-16 | 12, 6.7e-16 | 15, 2.1e-15 | 11, 2.7e-15 | `planted_k14.py:732-733` |
| `project/trend_*` | 2, 4.0e-15 | 2, 4.0e-15 | 2, 8.2e-15 | 0 | `planted_k20.py:677`, `planted_k21.py:681` (degree-1 `np.polyfit` over k) |
| `converge/ratiolaw_d2` | 5, 1.9e-16 | 0 | 5, 1.9e-16 | 0 | `abs()` of a Python complex (`planted_k20.py:259`) |
| total | 65 | 60 | 72 | 62 | |

The same 3-point fit-and-root pattern is at `planted_estimators.py:156-157` and `planted_k14.py:700-701`.

### 1.4 A code change since the files were made? No

Commits that touched the import closure of `planted_k21.py` (`closure.py`, 23 repository modules) after each JSON's commit
(`git log --format='%h %ad %s' --date=short fdfdd5e8..HEAD -- <closure>`):

| commit | date | file in the closure |
|---|---|---|
| 8f1609c2 | 2026-12-02 | `solver/data_best.py`, `solver/formula_zoo.py` (data path) |
| 87ce08e9 | 2026-11-13 | `sigma_err_fit.py` (import no longer sets `mp.mp.dps = 40`) |
| cbccd9d2 | 2026-11-13 | `planted_plants.py`, new `sigma_load.py` (parse at 300 digits) |
| cba9e08f, 64637bac, 449db6e1 | 2026-11-03..10 | `plot_selection.py`, `plot_delta.py` (figures) |
| 49a10414 | 2026-10-31 | `planted_k21.py` itself: after the K 20 JSON (`fdfdd5e8`, 2026-10-30), before the K 21 JSON (`3ab00d16`, 2026-11-01) |

The first six are after both JSONs (`git log 3ab00d16..HEAD -- <closure>` lists exactly them); `49a10414` only for K 20. The experiment that settles
it: export the commit that wrote each JSON, run the chain there, compare with HEAD's run on this machine.

| run | result |
|---|---|
| `git archive fdfdd5e8` → `treeA20`, K 20 chain, against `treeT` (HEAD, K 20 alone) | `cmp planted_checks_k20.json`: byte-identical |
| `git archive 3ab00d16` → `treeA21`, K 21 chain, against `treeS` (HEAD) | `cmp planted_checks_k21.json`: byte-identical |
| `treeS` K 20 (after the K 19 chain) against `treeT` | byte-identical; K 19's appended records do not reach K 20 |
| committed K 20 file now against its content at `fdfdd5e8` | `cmp`: identical (the file was not touched since) |

So the 2026-11-13 changes (`dps`, 300-digit loading) move no leaf here. Every rerun of the same code on the same machine is byte-identical
(K 20 in three trees, K 21 in two; separate processes, so also across string-hash seeds), and every random draw is seeded
(`default_rng(20)` at `planted_k20.py:708`, `(21)` at `planted_k21.py:712`, `(19)` at `planted_k19.py:897`, `(14)` at `planted_k14.py:688`).

### 1.5 Evidence that the platform's float64 moves `noise_shift`

`noise_probe.py TREE K --variant numpy` runs the stage's `stage_project()` verbatim with `np.polyfit` and `np.roots` wrapped to record, then
`cmp_probe.py` compares two kernels (`OPENBLAS_CORETYPE=Haswell` against `Nehalem`):

| check | K 20 | K 21 |
|---|---|---|
| `vals` handed to `np.polyfit(PP.NODES, vals, 2)`, bit-identical across kernels | 20 of 20 | 20 of 20 |
| `np.polyfit` output differs | 20 of 20 | 20 of 20 |
| `np.roots` output differs | 20 of 20 | 20 of 20 |

So everything upstream (mpmath, the seeded draws, `taus`) is platform-independent, and the two numpy calls are not.
Their error against an exact solve of the same float64 `vals` (`per_seed.py`; observed maxima over 20 seeds, in ulp(1) = 2^-52):

| | K 20 Haswell | K 20 Nehalem | K 21 Haswell | K 21 Nehalem |
|---|---|---|---|---|
| root of `np.polyfit`'s coefficients against exact root | 1.28 | 3.32 | 2.01 | 3.81 |
| `np.roots`' root against exact root of its own input | 0.94 | 1.02 | 0.98 | 1.52 |
| total, returned root against exact | 1.32 | 3.62 | 2.78 | 3.89 |
| largest relative error of `np.polyfit`'s coefficients (`cond_root.py`) | 1.57e-11 | 5.0e-12 | 1.56e-11 | not run |

The coefficient errors are of the audit's order (2.6e-12 to 4.5e-12 there, 5e-12 to 1.6e-11 here); the root is much less sensitive (relative condition number 2.4, `cond_root.py`), so the
root is off by 1–4 ulp. That is enough: the shift is 4e-10, 1 ulp is 5e-7 of it. The audit does not wrap `np.roots`
(`float64_audit.py` on `wip/i1175-audit` patches `eig` and `eigh`, lines 1274–1275, not `eigvals`), and measures the coefficients, not the
root of the polynomial they define.

Substituting the exact computation (`exact_chain.py TREE K OUT --exact --exact-lstsq`: every real 1-D `np.polyfit`, `np.roots` on its result
and every real 2-D `np.linalg.lstsq` done in mpmath at 60 digits, rounded once; the stage code is untouched, all eight stages run in order):

| comparison | K 20 | K 21 |
|---|---|---|
| default numpy: Haswell vs Nehalem, differing leaves | 60 | 62 |
| exact lstsq only: Haswell vs Nehalem | 35 (`noise_shift` 2, `trend_*` 2, `G` 12, `truth` 19; **no ring `*_rel` leaf**) | not run |
| exact 3-point polyfit + roots + lstsq: Haswell vs Nehalem | 2 (`trend_*` only) | not run |
| exact polyfit (all degrees) + roots + lstsq: Haswell vs Nehalem | **0 of 2671** | **0 of 2597** |
| exact fits vs committed file | 74 differ | 80 differ |

The last row says: with exact fits the result no longer depends on the kernel, and the committed file (Mac) still differs from it in 74 and 80
leaves, so its rounding is its own. I cannot name the Mac's routine (Accelerate or OpenBLAS NEON; its numpy version is not recorded).
The committed K 19 JSON stores `nodes_dir` = `/Users/nathan/Source/choptuik-large-d/solver/inner_amp/scan41J1250`, and the raw folders
`planted-k20-mac/`, `planted-k21-mac/` say "Machine: the Mac" (README, fetched into `mac/`).

`converge/ratiolaw_d2`: the only platform-dependent step is `abs(complex)`, which CPython hands to the C library's `hypot`. On Linux it gave
the correctly rounded value in 36 of 36 leaves (`hypot_check.py`). The Mac and win2 agree with each other and differ from it by 1 ulp in
6 (K 20) and 5 (K 21) leaves. I did not test the Mac's or Windows' `hypot`.

### 1.6 Ruled out

| candidate | ruled out by |
|---|---|
| code change since the files | byte-identical output of the commit that wrote each JSON (1.4) |
| unseeded random draw | all `default_rng` calls seeded; reruns byte-identical; `vals` identical across kernels |
| iteration or dict order | same |
| mpmath / gmpy2 / numpy version | Linux and win2 share numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0 and agree on the max leaf; kernel switch alone changes the leaf |
| python-flint / FLINT | not on this path |

Untested: which routine the Mac ran. The conclusion for the Mac rests on its being the one platform left, plus the kernel substitution on x86.

### 1.7 Consequence and options (not applied)

Quoted number: `check_numbers.py:2133`, "noise shift of arg_20" 4.2e-10, unit 0.1e-10. The platform spread (8.9e-16) is 1e4 times smaller
than the unit. K 21 is the same (`:1438`, 1.0e-9). Nothing quoted is at risk.

Option, if the leaves should be platform-independent: route the three fit sites through exact or double-double arithmetic (`la.polyfit`
exists, #1167). The in-process test above shows 0 differing leaves between kernels. It would change the committed values (74 and 80 leaves
differ from an exact run too), so regenerate once, on any machine.

## 2. The two matter fits

Commands (from `solver/matter/`), run **as written** in `treeDoc` (a `git archive HEAD` with my four edited files copied in; `PATH=~/venv/bin:$PATH`,
so `python3` is the venv's), outputs in `doc_cmd_sigdss.out`, `doc_cmd_ell.out`:

| script | command | printed number (docstring and note) | result file |
|---|---|---|---|
| `sigdss_etac.py` | `nice -n 10 python3 sigdss_etac.py 0.195` | `eta <= 0.195: 7 points (eta 0.1800..0.1928); a = 0.3585 (2/a = 5.579; 2/5.1428 = 0.3889), b = -0.3826, eta_c = 0.17022, max rel err 1.8e-04` | keys `"0.195"`, `"0.21"`, `"0.23"` (`jq -c '.fits\|keys'`) |
| `ell_fit.py` | `nice -n 10 python3 ell_fit.py l1_kc23r 5,6 3` | `variable 1/n, D >= 5.0 (5 points)` then `deg 2: lambda_inf free 2.65761 (rms 6.6e-03) \| lambda_inf = 2: rms 1.8e-03 …` | 6 fits (`jq '.fits\|length'` = 6) |

Controls (they must fail, and do): `python3 sigdss_etac.py` (default 0.2) prints `eta <= 0.2: 9 points …, eta_c = 0.17069`, `grep -c "eta <= 0.195"` = 0
and the keys are `["0.2","0.21","0.23"]`; `python3 ell_fit.py` (default `l1_kc23r 6,8,10 5`) writes 2 fits and `grep -c "lambda_inf free 2.65761"` = 0
(`ctl_sigdss_default.out`, `ctl_ell_default.out`).

Why these arguments (independent of the issue's reconstruction): the history is squashed (`7ad71cb9` merge for sigdss, `84e6b2c9` for ell; neither
message names arguments). The notes carry the values. `SIGMA_DSS.md` §4: "7 points with η ≤ 0.195 … η_c = 0.1702, a = 0.359 … 1.8×10⁻⁴; with η ≤ 0.21 and
0.23, a = 0.334 and 0.305", equal to the stored `"0.195"`, `"0.21"`, `"0.23"` entries (a = 0.3585, 0.3335, 0.3049). `ELL.md` §7's six table rows (D = 5–9 with 3 and
4 coefficients; D = 6–9 with 3; in 1/n and 1/D) equal the stored `fits` (λ∞ 2.658, 2.146, 2.458, 3.953, 0.555, 3.039; rms free and fixed to the printed digits)
and are exactly the windows `Dmin` 5 and 6 at degrees 2 and 3 (`deg + 1 > npts − 1` ends the loop).

Rerun against the stored file (`cmp_json.py`, `outdiff_files.py`, `ell_exact.py`, `sigdss_variants.py`):

| | `ell_fit.json` | `sigdss_etac_d4.json` |
|---|---|---|
| numbers (text rule), differ | 169, 83 | 75, 12 |
| numeric leaves, differ | 149, 83 | 72, 12 |
| largest relative difference | 7.07e-13 (`fits[1]/rms_free`) | 3.34e-08 (`fits/0.21/max_rel_err`) |
| issue's figure for win2 | 169, 83, 7e-13 | 75, 14, 8e-08 |
| structure (keys, D, lam, points) | identical | identical |

`ell_fit`: the data (`D`, `Delta`, `lam`, `lam0`) are bit-identical, only `np.linalg.lstsq` outputs differ. Against an exact (mpmath QR, 60 digits) solve of the same
data, the largest relative coefficient error is 3.15e-12 for the stored file and 3.01e-12 for the rerun (`ell_exact.py`; it is the near-zero coefficients
that carry the 1e-12). So both are float64 noise of the same size. The default and twelve `OPENBLAS_CORETYPE` settings (`ellv/<core>/`) leave 81–83 of 149 leaves
different; none reproduces the stored file. It cannot be reproduced to its last digit here. The file's platform is not recorded (the commit is the
ℓ-agent's of 2026-10-21; the Mac or a cloud machine).

`sigdss_etac`: the `"0.195"` entry reproduces: `a` and `eta_c` bit for bit, `b` to 2.9e-16, `max_rel_err` to 1.3e-12. The `"0.21"` and `"0.23"` entries do not:

| window | a | b | eta_c | max_rel_err |
|---|---|---|---|---|
| 0.21 (relative difference, stored → rerun) | 1.4e-09 | 4.6e-09 | 1.3e-10 | 3.3e-08 |
| 0.23 | 1.6e-09 | 6.7e-09 | 1.6e-10 | 1.9e-08 |

These are not rounding of a converged fit: `least_squares` stops at its default tolerances of 1e-8 (here status 1, gtol, at 0.21; status 2, ftol, at 0.23). With
`ftol = xtol = gtol = 1e-15` the 0.23 window moves by 7.7e-7 relative from the stored values, 0.21 by 6.2e-9 (largest over a, b, eta_c). So the stored 0.21 and 0.23
entries are not converged optima, and their later digits follow the path of the optimizer, which follows the platform's rounding. Six variants (default, two tolerance
settings, `dogbox`, `x_scale="jac"`, `jac="3-point"`) reproduce none of them bitwise (`sigdss_variants.py`). The quoted number is unaffected: `check_numbers.py:660`
reads the `"0.195"` entry's `eta_c`, 0.17021690071592613 (quoted 0.170, unit 1e-3).

`check_numbers.py` itself cannot run here: its `hopf_law` check imports `hpkernel` (not built; I was told not to build hp). I ran the two checks that read the
files, as `main()` evaluates them, with its one-unit-shift selftest (`run_two_checks.py`):

| check | pass | one-unit shift rejected |
|---|---|---|
| `other_matter_ell` | 12 of 12 | 12 of 12 |
| `other_matter_sigma` | 13 of 13 | 13 of 13 |

## 3. K 19: 4145 against 3412, 82361 against 87091

Cause: `planted_k19.py STAGE` without `--nodes` runs the original 960-bit procedure. The stored files were made with
`planted_k19.py STAGE --nodes scan41J1250` (`notes/PLANTED_SELECTION.md:1968`, "The script is `planted_k19.py STAGE --nodes scan41J1250`", and `:2032`).
The docstring's usage line has no `--nodes`. `planted_k20.py` and `planted_k21.py` select the node data at import, which is why they need no flag.

Counts of text numbers per key in `planted_checks_k19.json` (committed against the default-mode rerun in `treeS`):

| key | committed | default mode |
|---|---|---|
| `K19 converge` | 507 | 101 |
| `K19 real` | 358 | 31 |
| the nine other keys (`calib` 999, `recomplete` 642, `ring test` 635, `plant sigma18-19 deviation` 426, `project` 253, `converge under (a')` 115, `converge as written` 101, `combine` 84, `plants check` 12) | 3267 | 3267 |
| sum over the values | 4132 | 3399 |
| digit groups in the key names (`K19`, `18-19`) | 13 | 13 |
| whole file, win2's rule | 4145 | 3412 |

(507 − 101) + (358 − 31) = 733 = 4145 − 3412 (`k19_counts.py`). The jsonl: the default-mode `real` stage appends 3 records, `N0 scan39J1000` (1580 numbers),
`N0 scan39J1000 X1 flip sigma_19` (1573) and `… X2 scale sigma_19` (1577): 4730 = 87091 − 82361; the committed 80 records are an exact prefix. Default-mode
`converge` exits 1: `FAIL sigma_19: |a - b| = 3.39e-27 against err19 2.79e-27`, item 1(c), the stop recorded in `PLANTED_SELECTION.md:1893` and `:2009`.
The rerun also **overwrites** the stored `K19 converge` and `K19 real` keys with the 960-bit results.

With `--nodes scan41J1250` (`chain_nodes.sh`, tree `treeK19N`, 57 s, all nine stages exit 0):

| | committed | `--nodes` rerun |
|---|---|---|
| `planted_results_k19.jsonl` | 82361 numbers, 80 records | byte-identical (`cmp`) |
| `planted_checks_k19.json` text numbers | 4145 | 4147 (`K19 converge` 507 → 509: its `nodes_dir` string, `/Users/nathan/Source/…/scan41J1250` against `/home/sprite/out1183/treeK19N/…/scan41J1250`, has the digit groups 1183 and 19 more) |
| leaves | 3182 | 3182, same keys |
| numeric leaves differing | | 66 (+ the path); largest `project/noise_shift[0]` 3.4e-06, then the ring `*_rel` at 2.1e-11 |

Win2's 3412 and 87091 are reproduced exactly by the default mode here, so the counts are explained to the number. The remaining K 19 leaf differences
are the same float64 class as K 20 and 21 (not separately attributed).

## Could not do, and why

| | reason |
|---|---|
| compare every leaf with win2's regenerated files | not in `I1175-win2/`; I used `table.out` (first 20000 characters), the issue's quoted leaf and the aggregate `outdiff` |
| name the Mac's routine | no macOS or arm64 machine here; numpy version of the Mac run not recorded |
| `check_numbers.py` full run and `--selftest` | `hopf_law` imports `hpkernel` (hp not to be built); two relevant checks run instead |
| test Windows' or macOS's `hypot` | not available |
| SkylakeX kernel | this CPU has no AVX-512 (`OPENBLAS_CORETYPE=SkylakeX` fails) |
| K 22 | not asked |

## Discrepancies with the issue and the notes

1. The issue says the `noise_shift` difference is 8.9e-17 absolute, "under one rounding step of a number near 1". It is 8.9e-16 = 4 × 2^-52 (committed -1873352, Linux and win2 -1873348 quanta). The relative 2.1e-6 is right.
2. The issue says `sigdss_etac.py 0.195` differs in "a, b, eta_c to 1e-16". True for the `"0.195"` key only. The `"0.21"` and `"0.23"` keys differ in a, b, eta_c by 1e-10 to 7e-9 (Linux). Counts differ too: Linux 12 of 75, 3.3e-8; the issue 14 of 75, 8e-8 (win2).
3. The issue's reading "the audited `np.polyfit` error (4e-12) does not explain 2e-6 by itself": agreed. The rest is the root's 1–4 ulp error (polyfit then `np.roots`, which the audit does not wrap) against a quantum of 5e-7 of the shift.
4. `ell_fit.py`'s docstring says its data include "the D = 4 values"; the code reads only `data/<tag>.jsonl` (D = 5–9), and the stored file has D = 5–9. Not changed.
5. `planted_k19.py`'s usage line lacks `--nodes scan41J1250` (item 3). Not changed; proposal below.
6. The raw folder of the audit lacks the regenerated JSON files the task list names.

## Proposals, not applied

`planted_k19.py` docstring, after the usage line:

```diff
     nice -n 10 python3 planted_k19.py STAGE [--scratch DIR] [--mutate=...] [--data DIR]
+
+The stored planted_checks_k19.json and planted_results_k19.jsonl are `planted_k19.py STAGE --nodes scan41J1250` (see --nodes below).
+Without it the stages run the 960-bit procedure: `converge` exits 1 (item 1(c)), and `converge` and `real` overwrite their stored keys.
```

`check_numbers.py`: add to the docstrings of `other_matter_sigma` ("eta_c from the DSS band (sigdss_etac_d4.json, written by
`python3 sigdss_etac.py 0.195` in solver/matter)") and `other_matter_ell` ("ell_fit.json, written by `python3 ell_fit.py l1_kc23r 5,6 3`").
`AGENTS.md` asks `python3 check_numbers.py --selftest` after number changes; I could not run it (above).

## Uncommitted changes in `~/w1183`

`git diff --numstat`: `matter/ELL.md` (+5 −1), `matter/SIGMA_DSS.md` (+6 −2), `solver/matter/ell_fit.py` (+9 −1), `solver/matter/sigdss_etac.py` (+8 −1),
saved as `w1183_changes.diff`. Each states the command, the directory, the printed number, the window or argument that matters, and that a rerun
differs in the last digits; no measured difference is written into the notes (AGENTS: a quoted number needs a repository script that produces it).

## What each error bar is

| quantity | kind |
|---|---|
| ulp offsets from "exact" (§1.2, §1.5) | observed difference between numpy's result and an exact mpmath solve of the same float64 inputs; deterministic; not a bound. Maxima are over 20 seeds and two kernels |
| platform spread (4 quanta, 8.9e-16) | range over the sources listed in §1.2 (committed, three x86 settings, exact), not a bound |
| "stored vs exact 3.15e-12" | maximum over a fit's coefficients of the relative error; inflated by near-zero coefficients |
| leaf counts and max relative differences | exact comparisons of two files; no statistics |
| 7.7e-7 (0.23 window) | difference between two runs of the optimizer (default and `ftol` 1e-15), an estimate of the unconverged part, not an enclosure |

## Every number and its command

All scripts are in `~/out1183` (`probe/` for the experiments) and run with `~/venv/bin/python -I`; `TREE` as named in the text.

| numbers | command | output |
|---|---|---|
| 65/72 differing leaves, 2671/2597 leaves, categories | `cmp_json.py ~/w1183/solver/inner_amp/planted_checks_k20.json treeS/solver/inner_amp/planted_checks_k20.json`; `categorize.py` | `results/checks_k2?_tree*.json` |
| text-number counts and max relative | `outdiff_files.py OLD NEW` | |
| win2 leaves | `threeway.py K`, `leafmap.py K` | `threeway_k2?.txt`, `leafmap_k2?.md` |
| old-commit byte equality | `git archive fdfdd5e8 \| tar -x -C treeA20`; `chain.sh treeA20 20`; `cmp` | `treeA20/stage_out` |
| closure and commits | `closure.py treeT/solver/inner_amp planted_k21`; `git log fdfdd5e8..HEAD -- <closure>` | `closure_k21.txt` |
| noise_shift in quanta | `noise_table.py` (reads `treeS`, `treeN`, `treeSB`, `probe/exactall2_*`) | `noise_table.out` |
| `vals` identical, polyfit/roots differ | `OPENBLAS_CORETYPE=Haswell noise_probe.py treeT 20 --variant numpy` (and Nehalem), `cmp_probe.py` | `probe/probe_k2?_numpy_*.json` |
| ulp errors | `per_seed.py 20 probe_k20_numpy_Haswell.json probe_k20_numpy_Nehalem.json` | |
| coefficient errors, condition 2.4 | `cond_root.py probe_k20_numpy_Haswell.json` | |
| exact chains, 0 of 2671 and 0 of 2597 | `OPENBLAS_CORETYPE=… exact_chain.py probe/treeH 20 OUT --exact --exact-lstsq`, then `cmp_json.py` on the two OUTs | `probe/exactall2_k2?_*.json` |
| hypot 36 of 36 | `probe/hypot_check.py` | |
| K 19 per-key counts, 3 records | `k19_counts.py` | `k19_counts.out`, `results/results_k19_default.jsonl` |
| K 19 `--nodes` | `chain_nodes.sh treeK19N` | `results/checks_k19_nodes.json`, `results/results_k19_nodes.jsonl` |
| matter fits | `treeDoc`: the two documented commands; `ell_exact.py`, `sigdss_variants.py`, loop over `OPENBLAS_CORETYPE` in `ellv/` | `doc_cmd_*.out`, `results/*` |
| two check_numbers checks | `run_two_checks.py` | |
