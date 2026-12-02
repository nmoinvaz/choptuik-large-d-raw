# I1107-mac: form S at negative n = D - 2, the symbolic checks of step 1 and the solves toward Delta's singularity near e = -0.055

Machine: the Mac (macOS, Apple M-series laptop; at most 2 processes at nice 10). Run by t5o, a helper of the
coordinator t5, from 2026-12-02. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1107

Code: branch `wip/i1107-negn` of choptuik-large-d, scripts in `hp/i1107/`, the note `notes/NEG_N.md`. Python:
`~/venv-314/bin/python` (sympy 1.14.0, mpmath 1.3.0, numpy 2.5.4, scipy 1.18.1).

## step1/ (2026-12-02 16:05 UTC)

`negn_derive.py` from `hp/i1107/`, five symbolic checks, each with a control `--mutate=N` that must fail its check:

```
python3 negn_derive.py             # step1/negn_derive.log: 5 PASS, exit 0
python3 negn_derive.py --mutate=N  # step1/mutateN.log: check N FAIL, the others PASS, exit 1 (N = 1..5)
```

| log | 1 coupling 2n | 2 P = sqrt(n) p | 3 slow solution at n < 0 | 4 centre resonances | 5 SSH sigma | exit |
|---|---|---|---|---|---|---|
| negn_derive | PASS | PASS | PASS | PASS | PASS | 0 |
| mutate1 (kappa = n) | FAIL | PASS | PASS | PASS | PASS | 1 |
| mutate2 (a p^3 term) | PASS | FAIL | PASS | PASS | PASS | 1 |
| mutate3 (K > 0 at n < 0) | PASS | PASS | FAIL | PASS | PASS | 1 |
| mutate4 (parity broken in E4) | PASS | PASS | PASS | FAIL | PASS | 1 |
| mutate5 (g = K in sigma) | PASS | PASS | PASS | PASS | FAIL | 1 |

What they establish is in `notes/NEG_N.md` section 1.
