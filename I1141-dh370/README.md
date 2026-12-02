# I1141-dh370: bit-identity checks of hp on multishoot 5.1.0, multisolver 0.3.1 and multidouble 6.4.0

Machine: dh370 (Fedora, i7-8700, AVX2), native build (-C target-cpu=native, release-dev, feature python) of wip/hp-md6 6046ae8c.
PR: https://github.com/nmoinvaz/choptuik-large-d/pull/1141

`bits_1141_370.sh` built hp and ran `highm_check.py` ref (M 48/64/80), scaled, jets and the jets control `--mutate=kappa` against the stored references of #1137 (dh370 ~/Source/i1119/refs). Exits in `exits.txt`: ref, scaled and jets exit 0 (72, scaled, 28 outputs bit-identical); the control exits 1 (28 of 28 differ), as it must.
