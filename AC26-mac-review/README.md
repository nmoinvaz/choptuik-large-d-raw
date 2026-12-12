# AC26-mac-review: independent review of the d = 3 wave-map enclosure, and the reruns after its fixes

Machine: mac (Apple M5, macOS), python-flint 0.9.0, FLINT 3.6.0. Code: `solver/proof/wavemap_f1_enclose.py` of
https://github.com/nmoinvaz/choptuik-large-d, reviewed at e244bfece and fixed in 78c782470. The enclosure itself is in
`AC26-sprite3/`.

- `review/`: the reviewer's runs on the code as reviewed: the selftest, the f1 and f0 enclosures, a displaced centre,
  another chart layout (`enc_rm05.log`), f0 in f1's layout (`enc_f0_f1chart.log`, a false FAIL of the identity check),
  every mutation on both profiles (`mut/`), and its own non-rigorous series and Newton code (`indep.py`,
  `indep_rm05.log`), which puts f'(0) 2e-47 from the stored value.
- `fix/`: the same runs on 78c782470 (`runall.sh`, OUT the output folder; `runall2.log` the summary). Every run passes,
  f0 now also in f1's layout, every one of the 21 mutations fires on both profiles, and the run with no mutation and
  `--expect-fail` exits 1. `enc_f1.json` records `ok`, the FLINT version and the interval, unchanged.
