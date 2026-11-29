# I1119-mac: time of one relaxed-product square against its side, synthetic octo-double series (#1119)

Apple M5, one thread, nice 15, multidouble perf/relaxed-range at f53d4d4 (`examples/relaxed_profile.rs`, release,
`series::mullow` with the default `Cfg`). Each row of the logs is one square of a relaxed product, formed as the
relaxed product forms it: x = a[3 s + 1 ..] times y = b[s + 1 ..] (side s) and the transpose, 8 lanes of octo-double
coefficients, random mantissas in all 8 parts, log2 |coefficient i| on lane l = -rate (1 + 0.05 l) i + noise.

Six profiles (rate of a / rate of b, bits per index; noise half-width 1 bit unless stated): 0 / 0, 0.02 / 0.02,
0.02 / 0.007, 0.007 / 0.02, 0.001 / 0.0002, 0.02 / 0.007 with noise 6. The rates are the largest that keep every
coefficient above 2^-1022 up to index 4 s at s = 8192; the harness stops if one underflows. (A first run with rate 0.2
underflowed its operands to zero and is not kept.)

| side | squares | seconds | ns/term | block pairs | direct pairs |
|---|---|---|---|---|---|
| 256 | 12 | 0.003-0.003 | 38.5-48.8 | 1-1 | 0-0 |
| 512 | 12 | 0.005-0.007 | 20.6-27.9 | 1-1 | 0-0 |
| 1024 | 12 | 0.014-0.017 | 13.1-15.8 | 1-1 | 0-0 |
| 2048 | 12 | 0.029-0.099 | 6.8-23.6 | 1-1 | 0-0 |
| 4096 | 12 | 0.063-0.090 | 3.7-5.4 | 1-1 | 0-0 |
| 8192 | 12 | 24.833-81.549 | 370.0-1215.2 | 1-4 | 1-2 |

- A square of side 8192 is one pair (or a few) of more than 8192 terms, which `mullow_pairs` forms term by term
  (`LMAX_LOG2` = 13); at 4096 it is one FFT pair. The time per term then rises about 100 to 300 times.
- `series::cost` prices a pair past 8192 terms as an FFT (only a pair whose digits do not fit, `plan` = None, is
  priced term by term), so the plan does not avoid it.

Files: `relaxed_profile_256_4096.log`, `relaxed_profile_8192.log` (run `relaxed_profile --min 256 --max 4096` and
`--min 8192 --max 8192`), `summarize.py` (the table).

## bound/: the digit width of the float FFT against its length (#1119 step 2)

Apple M5, release build, `bound/model` (a scalar copy of multidouble's `series::pair`: digits to the inverse FFT,
octo-double 424 bits, exponent spread 128 bits, digits of `b` bits, t digits per coefficient as `plan()` takes them)
against an exact Goldilocks NTT. Input: every digit at full magnitude 2^(b-1), the same slab in all t digits, y the
reverse of x so that the output at la - 1 adds |.| of every term, la = lb = L/2, eight sign patterns (flat, alternating,
squares of 8, 64 and L/4, random, chirp, Rudin-Shapiro). `max|z-c|` is the largest distance of an inverse value to
the exact integer; the runtime check rejects a pair at 1/4, and a value at 1/2 or more rounds to the wrong integer.

- `sweep_h128.log`: 672 rows, L = 2^12 to 2^17, b = 16 to 10, libm twiddles and double-double twiddles (`--exact-tw`,
  `sin_cos` of the crate's DD rounded to f64). Run as `fftmodel --m 12,..,17 --b 16,..,10 --h 128 [--exact-tw]`.
- `fft_bound.py`: the proved bound B(L, b) (round to nearest, fma, no over- or underflow; twiddle error 5.66 u for
  libm and 0.71 u for DD tables). `--check sweep_h128.log` asserts every row is below its bound: 672 of 672
  (`check.txt`). `bound_table.txt` is B for spread 128 and 32.
- `summarize_sweep.py` (`sweep_summary.txt`): worst `max|z-c|` over the patterns beside B; `widths.py`
  (`widths.txt`): the widest b with B below 1/4 and 3/4, and with the measured worst below 1/8 and 1/4.
- `cost_model.py` (`cost_model.txt`): `pair_cost` of multidouble per product term for each width, against the
  4096-tiles.
