# I1169-dh170/resample: the bar for the exact resample_z, written before any run

Machine: dh170. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1169 (t5's order of 4 Dec 2026, step 1).
Written 19:29 UTC 4 Dec (the file's modification time), before the new path or its check was run.

## What is tested

`hpkernel.driver.resample_z(zh, M_old, M_new, K)`: trigonometric interpolation of every field block of a state, in
f64, lo parts dropped. The new path computes each output entry as the exact interpolation of the f64 input, to an
integer-arithmetic error bound far below one f64 rounding, then rounds it once to f64. No numpy FFT, no exp, no libm.
The old path (numpy's rfft and exp) stays as `method="numpy"`, the control.

## Truth, two independent routes (neither shares code with the new path)

- P1, planted, by hand. The input is the exact sample vector of a few harmonics with dyadic coefficients, at harmonics
  whose samples are themselves exact in f64 (cos of multiples of pi/3 and pi/2: values 0, +-1/2, +-1). M_old 48: even
  blocks a_0 = 3/8, a_16 = -5/16, a_24 = 7/32, a_32 = -9/64, a_48 = 11/128, odd blocks b_24 sin(24 theta), b_24 = 13/64.
  M_old 80: a_0 = 3/8, a_40 = -5/16, a_80 = 7/32, odd b_40 = 13/64. The truth at M_new is the sum of the harmonics up
  to min(M_old, M_new), evaluated at theta_n = pi n / M_new by mpmath cos at 100 digits, with the closed-form
  coefficients. Cases: 48 -> 8, 16, 32, 48, 64, 96, 128; 80 -> 48, 80, 96, 128.
- P2, generic. A direct evaluation of the formula (full-circle DFT coefficients by complex roots of unity from
  `mpmath.expjpi` at 60 digits, then the weighted sum) on (a) random f64 blocks with entries of widely different size
  (normal draws times 10^U(-3, 3), seeds 1..3, M_old 48 and 80, even and odd), and (b) the stored D = 3.7 states
  `lowDv_D3.7000_M48.npz` -> M 8, 16, 32, 96, 128 and `..._M80.npz` -> M 96, 128 (the input is zh + zl, as
  `highm_check.solver_at` forms it), all 56 blocks and Delta.

## Units

- ulp(t): `math.ulp` of the truth t (the spacing of f64 at the entry).
- floor: 2^-80 times the largest |truth| of the block. An entry with |t| below the floor is judged on |value| only.
- u_b: 2^-53 times the largest |truth| of the block (the rounding of the stored f64 at the block's scale).
- Every max below is an exact max over entries (mpmath difference at 400 bits), not a spread or an enclosure.

## Bars (pass criteria)

- B1, new path on P1: every entry with |t| >= floor has |new - t| <= 1/2 ulp(t) (the stored f64 is a correct
  rounding of the truth, which is the rounding of the stored part); every entry below the floor has |new| <= floor.
  The identity cases (48 -> 48, 80 -> 80) return the input bit for bit.
- B2, new path on P2: the same criterion, every entry.
- B3, bit determinism: the new path called twice, and with `np.fft.rfft`, `np.exp`, `math.cos`, `math.sin` replaced by
  functions that raise, returns the same bits and does not raise.
- B4, numpy as the control: the numpy path on P1 and P2 is sized in ulp(t) and in u_b with the same criterion. It is
  expected to fail B1 and B2 (noise near 2^-53 u_b at the entries below the floor, and entries more than 1/2 ulp off);
  if it passed everywhere the check would not tell the two paths apart, and that is reported.
- B5, mutation controls: each of four mutations of the new path must fail B1 on P1: a table entry off at bit 48 for
  every third q (`table`), the Nyquist weight 2 instead of 1 (`weight`), the parities swapped (`parity`), the top
  harmonic dropped (`topk`). Also the monkeypatched numpy path must raise in B3's setup (`numpy_raises`).
- B6, the integer error bound: with the table error taken as 1 unit of 2^-256 per entry, report the number of entries
  whose rounding is not fixed by the bound (the bound interval holds a midpoint between two f64). Expected: only
  entries whose exact value is zero or an f64 midpoint, in P1.

## Sizing and the ref table (steps 3, 4)

- The new path against numpy's at M 8, 16, 32, 96, 128 on the stored states: entries that differ, exact max in ulp of
  the new value and in u_b, the median.
- `highm_check.py ref --Ms=8,16,32,48,64,80,96,128` on the new path, saved; the control `--resample=numpy` must
  differ from the saved file at M 8, 16, 32, 96, 128 and must equal it at M 48, 64, 80 (those M are not resampled).
- The old ref files (Mac `T81/ref_main.json`, Windows `T45-win/scratch/t45/diag/ref_new.json`) hold M 8, 16, 48, 64, 80,
  96, 128 (no M 32). The new file at M 48, 64, 80 must equal them (they do not pass through the resample).

## Amendment at 19:31 UTC, before the check was run

The P1 odd blocks above are wrong and are dropped. A block's parity is the parity of the shift tau -> tau + pi: an even
block holds only even harmonics, an odd block only odd ones, and the planted sin(24 tau) is a harmonic of an even block.
No odd harmonic of M_old 48 or 80 has exact samples in f64 (an odd k with k / M_old a multiple of 1/3 or 1/2 needs
M_old = 3k or 2k). The odd blocks are tested by the interpolation property instead, which is exact for any input:

- P1a: the even-block planted case as written (even harmonics only), cases as listed. B1 applies.
- P1b: the interpolation property. Random dyadic f64 blocks, both parities (seeds 1..3, M_old 48 and 80, entries
  integer / 2^20 times 10^U(-3, 3) rounded to 30 bits), M_new = c M_old, c = 1, 2, 3. The value at node c m of the new
  grid is the input value at node m, bit for bit (node pi c m / (c M_old) = pi m / M_old). B1b: all such entries equal
  the input exactly; the numpy path is sized on the same entries.

B1 (planted) then reads: P1a within 1/2 ulp or below the floor, P1b bit for bit. Everything else is as written.
