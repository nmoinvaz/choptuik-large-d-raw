# I1169-mm5: hp's bit checks on arm64 macOS with multidouble 6.9.0 (#1169)

Machine: mm5 (Mac mini M5 Pro, 18 cores, 48 GB, arm64 macOS), run by t5 through hc as a background job (no runner session).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169

Code: wip/i1169-stage at 8834de82 (merged into main as 9a8f86fc), built natively with `hp/build.sh` (16 min, 15.4 GB peak, `checks/build2.log`).

- `i1169_arm2.sh`, `i1169_arm2.log`: the build and the four checks. ref (against `I1169-dh370/ref_md690/ref_md690.json`, M 8-128) PASS 192 bit-identical; scaled (against `T81/scaled_main.json`) PASS. lu and jets ran without the stored inputs file beside the jets reference: lu stopped on FileNotFoundError, and jets built its own M 32 input (the exact resample, which differs from the stored numpy resample by design), so 12 of 28 differed, all at M 32.
- `i1169_arm3.sh`, `i1169_arm3.log`: the same build with `I1169-dh170/jets_md680/jets_md680_inputs.npz` (blob 6e804f1c) in place. lu PASS 31 bit-identical, its control `--mutate=norefine --Ms=32` FAIL 16 of 20 (must fail); jets PASS 28 bit-identical, its control `--mutate=kappa` FAIL 28 of 28 (must fail).
- `checks/`: every check's log (`*.3.log` from the third pass).
