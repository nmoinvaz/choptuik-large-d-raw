# I1145-macm3: bit checks of main's hp (785a06e0, multidouble 6.4.0, multishoot 5.1.0, multisolver 0.3.1) on an ARM Mac

Machine: macbook-air-m3 (Apple M3, macOS 26.3.1), native NEON build (`release-dev` profile). Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1145

`bits_1145_m3.sh` built main at 785a06e0 and ran `highm_check.py` against the stored references:
`ref --Ms=48,64,80` (72 outputs bit-identical), `scaled` (PASS; its order-7 scale control fires), `jets` (28 outputs
bit-identical) and the control `jets --mutate=kappa` (28 of 28 differ, exit 1, as required). `exits.txt` has each
stage's exit code and UTC time; `site.txt` names the kernel and multidouble package the checks loaded.
