# I1135-mac/row17: re-run of #1077's checks for FORMAL.md rows 17 and 24, the Krawczyk step of Theorem A

Machine: Nathan's Mac (Apple silicon), Mathlib v4.34.1, python-flint 0.9.0, FLINT 3.6.0, LEAN_NUM_THREADS=2, nice 10.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1135
Code: `lean/DSS/Krawczyk.lean`, `KrawczykN.lean`, `M1capd.lean`, `M1arb.lean`, `M3cert.lean`, `M5cert.lean` (#1077),
branch `wip/i1135-lean-paper` at 260e4b30. `lake build DSS`, `review/Axioms.lean`, `review/MustFail.lean`,
`review/Mutations.lean` and `review/NonVacuous.lean` passed in the same session's `ci_review.py` run
(`../row9/build.log`, `../row9/ci.log`).

| file | command (from `lean/` unless noted) | exit |
| --- | --- | --- |
| `regen.log` | `bash review/regen_check.sh WORKDIR python` (the exporter on the 4 saved sources, with and without the widening: the 8 files of `DSS/`, byte for byte) | 0 |
| `reproduce_all.log` | `python3 review/reproduce.py all` (the instances against the saved data by the exact and the arb routes, no exporter code) | 0 |
| `reproduce_mirror.log` | `python3 review/reproduce.py mirror` (Lean's `check` in exact rationals on the 8 files: each verdict as Lean proves it) | 0 |
| `reproduce_controls.log` | `python3 review/reproduce.py controls` (23 mutations of the read data; all must fire) | 0 |
| `planted.log` | `python3 review/planted.py WORKDIR` (the planted affine map through the exporter's `capd` path) | 1 |
| `planted_rerun.sh`, `planted_rerun.log` | `bash planted_rerun.sh WORKDIR` (the same three generated files with `/-` in the header's source path written `/_`; PlantedIn compiles, PlantedOut and PlantedInT fail at `decide`) | 0 |

`planted.log` fails for a reason outside the check: WORKDIR was in the session's scratchpad, whose path contains
`/-`, and the exporter writes the source path into the file's `/-! ... -/` header, where `/-` opens a nested Lean
comment. Every case then stops at "unterminated comment". No instance in `DSS/` has such a path.
