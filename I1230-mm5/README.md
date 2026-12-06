# I1230-mm5: #1230 factored form S, fitting the 24 near-null coordinates across D (mm5's work)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1230

Result: the fit across D does not reach the 1e-26 level; v22 and v23 are predicted at D 1000 to 1.1e-7 and 8.5e-8 against 1.4e-21 and
2.7e-22 needed. The R_B test has no verdict. The port kernel (c208f3824) passes K1 at 3.67e-131 (bar 1e-100) but is not bit for bit the old kernel's (REPORT.md section 7). Read [REPORT.md](REPORT.md) first.

| path | what it holds |
|---|---|
| `REPORT.md` | the report: premise, R_B test, availability, planted test (registered FAIL on rule 3) and its amendment, the real fit, discrepancies |
| `rb_test/` | t5's test of whether R_B can be dropped with the 24 coordinates frozen at their true values (planted D 1000 state z0). `criteria_rb.md` (written before the script), `rb_test.py`, `run_rb_mutations.sh`, kernel builds (`build_kernel*.sh/.log`), the old-kernel logs `rb_old_*.log`, `rb_test_old.json`, `rb_F.json` (F rows cache), the port kernel's (c208f3824) `rb_port_*.log`, `rb_test_port.json`, `rb_F_port.json`, `run_rb_mutations_port.log` |
| `step1/` | steps 1 to 3 (below) |

`step1/`:

| files | what |
|---|---|
| `V_D1000.json`, `v_basis.py/.log` | V (24 near-null vectors) and w = V^T e_Delta of D 1000's K |
| `avail.py`, `avail.json` | where each coordinate can be formed (held part at most 1e-21) |
| `coords.py`, `make_starts.sh`, `join_start_held.py`, `starts/`, `starts_mut/`, `starts_bad_held_check/`, `coords_all.json`, `coords_starts.*`, `control_d1000.py/.log` | the ladder states joined to x_J = sqrt(1/2) and their 24 coordinates; the D 1000 wiring control; mutated starts |
| `fitlib.py` | the across-D fit (Chebyshev basis in 1/(D-1), degree by leave-one-out, three error bars) |
| `criteria_step2.md`, `criteria_step2_amendment.md` | the planted test's pass rule (before the run) and its amendment (before the real fit) |
| `planted_fit.py`, `planted_fit_v22v23*.json/.log`, `score_planted.py`, `score_planted_t15.txt`, `score_planted_t21.txt` | the planted-truth test and its scoring |
| `fit_real.py`, `fit_real.json`, `fit_real.log` | the real fit of v22 and v23 and the other 22 coordinates' stored values |
| `crosscheck_fit.py`, `crosscheck_fit*.log` | independent second implementation of the fit and its `--mutate=degree` control |
| `preview_partial.*` | a code-path check on part of the coordinates only: not a result |

Reproduce the real fit from this folder, with a Python that has mpmath 1.3.0 (the main repository's requirements.txt; the logs were made
with Python 3.14): `python -I step1/fit_real.py step1/coords_all.json step1/V_D1000.json --out=fit_real.json --ks=22,23` prints the table of
REPORT.md section 4 (checked 2026-12-06: `a` equal to the stored file). Its cross-check: `python -I step1/crosscheck_fit.py
step1/coords_all.json fit_real.json` prints "worst 4.65e-40 ... mismatching coordinates: none".
