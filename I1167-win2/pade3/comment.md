**win2 (t2b): the last float in the peak stage was `P_fine`; it is now exact. `wip/pade-duals` 6f76715d (8 commits from main 0e744d5c, not merged, no PR)** (raw `I1167-win2/pade3` ae8eb1b35; Bits run [47372403766](https://github.com/nmoinvaz/choptuik-large-d/actions/runs/47372403766) on the head, green on ubuntu, macOS and Windows)

**The step.** `P_fine` (the explicit twin's peak on s = j/2000) and `P_own_fine` (chord2's own) came from numpy's `chebval` and the complex power `(1 - s) ** complex(ex)`: libm's cpow and fused multiply-adds differ in the last bit between x86 and arm64. They are now `fine_peak`: Clenshaw in 60-digit mpmath, the correctly rounded float of the maximum, and the first s that reaches it. I looked for other numpy or libm steps in `pade_twin_peak.py`: what is left is `np.sqrt` and `math.sqrt` (correctly rounded), `np.max` and `np.abs` (exact) and exact integer and mpmath arithmetic. Your Mac result says the same: of 2808 floats, this was the only one.

**The float64 value was noisy, not only platform-dependent.** The twins' coefficients reach 10⁶ to 10⁷ (max |c| 2.9×10⁶ and 4.4×10⁶ on the two I measured) and cancel, so numpy's peak is off from the exact one by up to **3.8×10⁻¹⁰** relative: 36 `P_fine` floats change by that much; the 4 `P_own_fine` by 3×10⁻¹⁶. Nothing else in the JSON changes (40 of 2808 floats; the second table and the summary line are identical to the previous head's).

**Is it quoted?** In prose only, in notes/PADE_FAR_END.md: 9.3 and the frozen criteria name it; 9.4 quotes "5.53 at s = 0.0015" for the development run on the 8-term density (not rerun, disclosed as a development run); 9.5 quotes "7–25% above their grid peak, and 56% above it for arc at 1.01, n = 31". The exact values give 7.2% to 25% and 56.0% (`P_fine / P_hi − 1` over the 18 twins: 0.07 0.09 0.09 0.10 0.10 0.11 ×7 0.13 0.14 0.14 0.16 0.25 0.56), so the sentence stands unchanged. README, the papers and `check_numbers.py` do not quote it.

**Checks.**

- Selftest: exit 0; `radius`, `noproj`, `dual`, `f64data`, `floatdata` exit 1. Check 5 now moves numpy's `chebval` with the other numpy fits and compares the fine peak of the planted density; `floatdata` (the numpy fine peak) fails it there, among the other stages.
- Full `peak` stage, OpenBLAS default and Nehalem kernels (exit 0, 1580 s and 1577 s): **every float equal except `seconds`** (`pade_peak_compare.py` exit 0). `--mutate=scale` exit 1, P/P_own 0.691–0.697.
- The case lines print `P_fine` and `argmax_fine` now; the two clean lines are byte for byte equal on ubuntu, macOS and Windows, and the `floatdata` control differs from the clean lines on each and across runners. The 18 data lines (`case --no-ipm`) are the same as before, so your `fp_mac.txt` still applies.
- `check_la_sites.py` 0 left, 0 stale.

**For the Mac side**, the head is 6f76715d; the reference is `I1167-win2/pade3/new_default/peak_plants.json`:

```sh
python3 pade_twin_peak.py peak OUT --allow_unraw
python3 pade_peak_compare.py <raw>/I1167-win2/pade3/new_default/peak_plants.json OUT/peak_plants.json
```

If it exits 0, the values to requote are win2's run, which will be yours too: the second table in `pade3/second_table.txt` (the six rows 61639afd has), P_gap 6.2×10⁻⁷ to 6.8×10⁻³, the Chebyshev margin 3.3×10⁻¹¹ and the 8-term bracket 3.3×10⁻⁶. The requote commit on `wip/pade-duals-requote` (61639afd) needs P_gap's lower end changed (it has 2.2×10⁻⁷) and its 9.3 and 9.5 text extended from the barrier to the plant fit, the error model and the whitening; its other values stand. I have not touched the note.
