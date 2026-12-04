# I1167-win2/pade3: the last float64 step of the peak stage, P_fine (t5's order of 4 Dec 2026, #1167)

Machine: win2 (Windows 11, x86-64), runner t2b. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1167. Branch `wip/pade-duals` of choptuik-large-d, head 6f76715d (8 commits from
origin/main 0e744d5c, not merged, no PR). venv-i1167fa as in `../pade2/README.md`. t5's Mac run of f65fdb71 (raw `I1167-mac/pade_peak2`, b1218b35f): the case check equals win2's
18 of 18, and the peak stage equals it in every float but `/1.01/twins_ctx/chord2/31/P_fine`, one ulp (3.2e-16 relative).

## The step

`P_fine` (the explicit twin's peak on s = j/2000) and `P_own_fine` (chord2's own) were evaluated with numpy's `chebval` and the complex power `(1 - s) ** complex(ex)`: libm's cpow
and fused multiply-adds (arm64) differ in the last bit between platforms. They are now `fine_peak`: Clenshaw in 60-digit mpmath and the correctly rounded float of the maximum.
The float64 value was itself noisy: the twins' coefficients reach 1e6 to 1e7 (max|c| 2.9e6 and 4.4e6 on the two I measured) and cancel, so the numpy peak is off from the exact one by up to 3.8e-10 relative (36 `P_fine`
floats changed by that much; the 4 `P_own_fine` by 3e-16: `compare_new_vs_previous_head_pade2.txt`). Nothing else in the peak stage's JSON changed: the second table and
the summary line are the same (`second_table.txt` against `../pade2/second_table.txt`). I looked for other numpy or libm steps in the file: `np.sqrt` (correctly rounded), `math.sqrt`,
`np.max` and `np.abs` (exact) and the exact `np.arange(FINE) / FINE`, which no longer feeds a result.

## Evidence

- `selftest/`: clean exit 0; `radius`, `noproj`, `dual`, `f64data`, `floatdata` exit 1. Check 5 now includes the fine peak of the planted density with numpy's `chebval` moved by 4e-16;
  `floatdata` (the numpy fine peak) fails it at `fine peak value` among the other stages.
- `cases/case_all18_data_only.txt`: the 18 data lines, equal to `../pade2/cases/` (the case lines now also print `P_fine` and `argmax_fine`).
- `new_default/`, `new_nehalem/`: full `peak` stage, exit 0 (1580 s, 1577 s); `compare_default_vs_nehalem.txt`: zero floats differ except `seconds` (`tools/pade_peak_compare.py`, exit 0).
  `new_scale/`: `--mutate=scale`, exit 1, P/P_own 0.691-0.697.
- `ci/run47372403766_6f76715d/`: Bits run on the head, green on ubuntu, macOS and Windows. The two clean case lines (with P_fine) are byte for byte equal on the three runners; the
  `--mutate=floatdata` control differs from the clean lines on each and across runners; the selftest passes and its five mutations fail on each runner.

Is P_fine quoted anywhere? notes/PADE_FAR_END.md, in prose: 9.3 (line 819) and the frozen criteria (835) name it; 9.4 (844) quotes 5.53 at s = 0.0015 for the development run on the 8-term
density, which was not rerun and is disclosed as such; 9.5 (888) quotes "7-25% above their grid peak, and 56% above it for arc at 1.01, n = 31". The new values give 7.2% to 25% and 56.0%
(`P_fine / P_hi - 1` over the 18 twins: 0.07 0.09 0.09 0.10 0.10 0.11 x7 0.13 0.14 0.14 0.16 0.25 0.56), so the sentence stands. README, the papers and check_numbers.py do not quote it.
