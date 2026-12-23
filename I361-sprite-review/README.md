# I361-sprite-review: independent review of Lemma Z for every order (P6_route3.md 10.19, 10.20), a second implementation

Machine: Fly sprite (x86-64 Linux, 8 cores), headless run for t5. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Code: `solver/proof/route3_lemmaz_rev.py`, note `proof/lemmaZ_review.md`. `REPORT.md` has every command with its exit code, `cmds.log` the
command lines, `runs/` the final logs, `forecast.md` the forecasts and scores, `rr361q/` the coordinator's rerun of nine checks and controls.
The tables (`t99_2910.pkl`, `t21_6000.pkl`, `t41_6000.pkl`, 13 MB) are not kept: `--rebuild` writes them again byte for byte in 10 minutes.
`direct_cut_553.log` is unfinished here; its end is added when that run ends.
