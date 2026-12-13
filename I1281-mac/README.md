# I1281-mac: the hp_bits references on multidouble 9.0.0, multisolver 0.8.0 and multishoot 9.0.0

Machine: the coordinator's Mac (macOS 27, Apple M5, NEON build), 2026-12-13. Issue: https://github.com/nmoinvaz/choptuik-large-d/pull/1281

The build is a native release build of hp at c522d6e6d (PR #1281's first commit: main e0e22a58c with the three crates
bumped), made with `hp/build.sh` and the low-memory recipe
(`CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16`), which gives the same bits as fat LTO
(#600, #604). multidouble's Python package is at 40c4a553, the commit `hp/pyproject.toml` names. The commands are
I1276-mac's, run from `hp/` on the same plans and inputs (those of `I1276-mac/jets/jets_md800.json`).

The commands, run from `hp/` with `--save` into this folder (times on this Mac at nice 10):

- `highm_check.py ref --save=ref/ref_md900.json --Ms=8,16,32,48,64,80,96,128` (519 s)
- `highm_check.py scaled --save=scaled/scaled_md900.json` (305 s)
- `highm_check.py jets --compare=I1276-mac/jets/jets_md800.json --save=jets/jets_md900.json` (77 s). It runs on that
  file's plans and inputs, so `jets_md900_inputs.npz` holds the same bytes as `jets_md800_inputs.npz` (sha256
  a68ea5746c8d...).
- `highm_check.py lu --inputs=I1276-mac/jets/jets_md800.json --save=lu/lu_md900.json` (1165 s), on the inputs every lu
  reference has used.

Against `I1276-mac` (multidouble 8.0.0), every difference comes from 9.0.0's divide:

| check | hashes that differ | unchanged, among others |
|---|---|---|
| ref | 122 of 192 | the plan, the pivots and the f64 Jacobian at M 8, 16, 32, 96 and 128 |
| scaled | 12 of 18 | the pivots, the horizon's high parts and the residual's low parts; the four finite flags agree |
| jets | 18 of 28 | the three inputs and plans |
| lu | 24 of 31 | the inputs, plans and pivots |

In `ref` the plan itself (`segs`) changes at M 48, 64 and 80, and with it the pivots, the f64 Jacobian and the high
parts there: the planner's step roots come from multidouble's `DD::powr`, which divides. At every M the low parts of
the centre and horizon series and of the Newton and mixed steps change.
