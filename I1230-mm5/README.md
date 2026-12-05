# I1230-mm5: #1230 factored form S, fitting the 24 near-null coordinates across D (mm5's work)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1230

| folder | what it holds |
|---|---|
| `rb_test/` | t5's test of whether R_B can be dropped with the 24 coordinates frozen at their true values (planted D 1000 state z0): criteria, script, outputs |
| `step1/` | steps 1-3: V of D 1000's K (`V_D1000.json`, `v_basis.py`), where each coordinate can be formed (`avail.py`, `avail.json`), the state map and coordinates (`coords.py`, `make_starts.sh`, `join_start_held.py`), the fit (`fitlib.py`, `fit_real.py`), its independent cross-check (`crosscheck_fit.py`), the planted-truth test (`planted_fit.py`, `criteria_step2.md` written before it ran). `preview_partial.*` is a code-path check on the p1, c0, m_h parts of the coordinates only: not a result |
