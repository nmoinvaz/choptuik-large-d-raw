# I687-dh370: entire_cert_omega.py on x86-64 Linux against the Mac's logs (#687)

Machine: dh370 (Fedora 45, i7-8700). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/687
Python 3.14.10, python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0 (`~/Source/venv-prab-M`), 2026-12-18.

Runs: `cd solver/proof && python3 entire_cert_omega.py real` and `... planted`, at the branch `wip/i687-half`
(3169f9b9, the strings' rounding in the (H_σ) radii) and the real stage at main d0173852 (before it).

- `real_3169f9b9.out`, `planted_3169f9b9.out`: the printed output equals the first section of the Mac's stored
  `solver/proof/logs/entire_cert_omega_real.log` and `entire_cert_omega_planted.log` on the branch line for line
  (the planted P3 bound reads 45.49 here too).
- `real_json_3169f9b9.diff`, `real_json_main.diff`: the JSON the real stage writes differs from the Mac's in the last
  digit of seven floats, the raw far-end fits (`far`, `r_raw`, `b_raw` of HT22 and HT19), on the branch and on main
  alike. They come from `entire_cert.ratio_fit`'s float64 `np.linalg.lstsq`, an exempt site of check_la_sites.py.
  The certificate uses r rounded up to 4 digits and b rounded down to 3, which are equal on both machines. So no printed
  number and no verdict differs, but the JSON is not bit for bit equal across platforms.
