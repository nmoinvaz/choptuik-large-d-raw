# I361-mac: route 3 tuned-input test at orders 9 and 11, and the nu dependence of C2 and the envelope X-bar

Machine: MacBook Air (Apple M5, 10 cores, 32 GB, macOS 27.0.1), python-flint 0.9.0, mpmath 1.3.0, Python 3.14 (venv-314),
runs at nice 10, at most 2 processes at once.

Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/361

Script: solver/proof/route3_tuned.py of the branch wip/i361-tuned (notes/P6_route3.md section 10.7).

Files (logs are stdout with the exit code appended):

- `baseline/tuned_K7_J800_serial.log`: route3_tuned.py 7 800 at main 7d84d81c (before #361), serial amp_flint.Amp.
- `planted.log`, `planted_mutate_nonu.log`: route3_tuned.py --planted (PASS, exit 0) and its control --mutate=nonu
  (FAIL, exit 1).
- `k7/`: route3_tuned.py 7 800 on AmpPar (with --out JSON), its --mutate=demix control, and the --serial reference.
- `k9/`: `pilot_*` is the K = 9 pilot (code 02ed106f; .time is /usr/bin/time -l), `tuned_K9_J800.*` the same run on
  code 63895299 (late envelope added), and its --mutate=demix control.
- `k11/`: route3_tuned.py 11 800 (legacy fit, code 63895299) with --out JSON and /usr/bin/time, and its demix control.
- `k11/tuned_K11_J800_diag.*`: the legacy K = 11 run again on code 9a2fd612, for the late-ratio diagnostic column.
- `k9phys/`, `k11phys/`: the reruns with --fit=phys (640 bits), code 9a2fd612; `crashed_*` is the first K = 9 attempt,
  which stopped on a KeyError for the untuned background (fixed in 9a2fd612).
- `k11phys_J1600/`: K = 11 with --fit=phys at J = 1600 and its demix control (code 9a2fd612).
- `k7/final_*`: route3_tuned.py 7 800 and its demix control on code cc5625e8 (the table is the baseline's, digit for
  digit), and `planted*.log` on the same code.
- `fits_K9_J800.log`: route3_tuned.py 9 800 --fits (code 491cfbc2), the legacy tuned constants against the phys ones.
- `amp_flint_par_legacy_K11_J800.*`: amp_flint_par.py 1.0 11 800 (legacy fit), for the fit residuals of each tuning.

The write-up is notes/P6_route3.md section 10.7 on the branch wip/i361-tuned.
