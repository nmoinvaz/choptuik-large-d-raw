# I1143-dh370: bit-identity checks of hp taking series, sums, sub-blocks, tangents and lane constants from the crates

Machine: dh370 (Fedora, i7-8700, AVX2), native build (-C target-cpu=native, release-dev, feature python) of wip/hp-adopt-md6 7d08f541.
PR: https://github.com/nmoinvaz/choptuik-large-d/pull/1143

`bits_1143_370.sh` (the recipe of I1141-dh370) ran `highm_check.py` ref (M 48/64/80), scaled, jets and the control `jets --mutate=kappa` against the stored references (dh370 ~/Source/i1119/refs). Exits in `exits.txt`: ref, scaled and jets exit 0 (72, scaled, 28 outputs bit-identical); the control exits 1 (28 of 28 differ).
