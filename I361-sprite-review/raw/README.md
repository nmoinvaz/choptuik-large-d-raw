# I361-sprite-review: independent review of Lemma Z for every order (10.20): tables, logs, controls

Machine: Fly sprite (x86-64 Linux, 8 cores), 2026-12-23. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: `solver/proof/route3_lemmaz_rev.py` (no import from `route3_super.py`), branch `wip/i361-zreview`; write-up `proof/lemmaZ_review.md`. Inputs read: `crude351.pkl` (folder
`I361-sprite-level/`), the author's `exf99_2910.pkl` and `exf21_6000.pkl` (comparison only).
Files: `tab/t99_2910.pkl`, `tab/t21_6000.pkl`, `tab/t41_6000.pkl` (majorant tables of the orders <= N0 made by `--rebuild N0 L crude351.pkl OUT --crude53`; N0 = 99 and 21 are
byte for byte the author's), `runs/final_*.log` (`--all`, unmutated and with `--mutate=order|weight|lapse`; the last line `EXITCODE n`), `cmds.log` (cheap commands with their exit codes),
`lemma_*.log`, `direct_*.log` (order-resolved runs), `env_*.log`, `forecast.md`.
