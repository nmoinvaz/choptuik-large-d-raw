# I1133-mac: Lean 4 build, axioms and must-fail logs of band 1 of the factored form S (#1133), and a sympy cross-check

Machine: Mac (Apple M5, macOS 27.0.1). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1133

Lean v4.34.1 and Mathlib v4.34.1 (`lean/lean-toolchain`, `lean/lake-manifest.json`), Mathlib from `lake exe cache get`.
The Lean sources are in choptuik-large-d, branch `wip/i1133-lean`: `lean/DSS/FactoredBand1.lean`,
`lean/review/Axioms1133.lean`, `lean/review/MustFail1133.lean`. The checks they replace are those of
`hp/derive_band1.py`, branch `wip/i1129-factored` at 97e30d72.

| file | what | source commit | exit |
|---|---|---|---|
| `build0.log` | tail of `nice -n 10 lake build` before the #1133 file (8944 jobs) | main bbac6630 | 0 |
| `build_fb1.log` | tail of `lake build DSS.FactoredBand1` with items 1–4 and the series link (8924 jobs) | 5ddae49b | 0 |
| `build3.log` | tail of `lake build` with every lemma, the real-N versions and 11 controls (8945 jobs, no warning) | 6e388744 | 0 |
| `build4.log` | `lake build` at the branch head: up to date (FactoredBand1.lean is the same as at 6e388744) | cba4adbf | 0 |
| `axioms1133.txt` | `lake env lean review/Axioms1133.lean`: 39 theorems, each `[propext, Classical.choice, Quot.sound]` | cba4adbf | 0 |
| `mustfail1133.txt` | `lake env lean review/MustFail1133.lean`: nine mutated statements under the true proofs, nine errors | cba4adbf | 1 (required) |
| `mkmustfail.py` | the script that writes `MustFail1133.lean` from the true theorems, changing only each statement | | 0 |
| `sympy/band1_xcheck.py`, `.out` | the Lean formulas (split map with natural-number subtraction, inverse, log-derivative) against sympy series for N = 0..7, j = 0..N + 2, and the numbers quoted by the controls | | 0 |
| `sympy/band1_xcheck_{pow,binom,sign,lam}.out` | the same with one formula broken | | 1 each |

Run the Lean checks from `lean/` of the code repository with `nice -n 10 env LEAN_NUM_THREADS=2`. The sympy script
ran with sympy 1.14.0 (Python 3.14): `python band1_xcheck.py` and `python band1_xcheck.py --mutate=NAME` for NAME in
pow, binom, sign, lam. `mkmustfail.py` runs from `lean/`.
