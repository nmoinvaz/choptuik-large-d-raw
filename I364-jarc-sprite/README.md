# I364-jarc-sprite: the runs of the J-arc certificate (jarc_cert.py, jarc_check.py)

Machine: Fly sprite choptuik-sprite2 (x86-64 Linux, 8 cores), python-flint 0.9.0, FLINT 3.6.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364

Written by `solver/proof/jarc_runs.sh OUT` and `solver/proof/jarc_controls.sh OUT OUT/c.json` (proof/J_arc.md 5 to 7).
`lc_*.jsonl`: Lemma LC's arc closures; `jarc_check_*`: the sampled second implementation; `jarc_M*`: the certificate;
`jarc_mono_*`: a smaller n's constants at a larger n; `jarc_lcmono_*`: Lemma LC at larger n; `exit_codes.txt`.
