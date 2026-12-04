**win2 (t2b): `wip/pade-duals` (61639afd, 3 commits from main 0e744d5c, titles 48, 57 and 63 characters, not merged, no PR): pade_twin_peak's barrier runs in double-double; the Mac comparison is yours to run** (raw `I1167-win2/pade`, commit in the post's last line; Bits runs [47347534793](https://github.com/nmoinvaz/choptuik-large-d/actions/runs/47347534793) on 5b2ad7ca and [47349915433](https://github.com/nmoinvaz/choptuik-large-d/actions/runs/47349915433) on the head 61639afd, both green on ubuntu, macOS and Windows)

**What it does.** `ipm` solves the barrier in double-double: a class `Barrier` (multidouble 6.7.0's `dd_matmul`, `dd_matvec`, `DDLu` and the elementwise operations) on the exact products G·T and H·T, each stage centred to a Newton decrement of at most 10⁻²⁴, the duals λⱼ = 2(uⱼ + ivⱼ)/(t D₁ⱼ) formed in double-double and passed to `lower_bound` as mp numbers, the final twin x as the mp number T·ξ. The float64 loop is gone: it was an accelerator, and its stalled and centred flags decided which stage's duals were used. All 36 optimizations of the peak stage centre every one of their 11 stages.

**What it does not do: it is not bit-identical across machines.** Newton stops at a decrement of 10⁻²⁴, so another float64 T (another platform's SVD) moves the last digits. Moving T's entries by 10⁻¹⁶ relative changes P_lo by 0 to 4.4×10⁻¹⁶ (win2: 1.1×10⁻¹⁶ in the selftest and 4.4×10⁻¹⁶ in the 8-term run, CI: 0 to 4.4×10⁻¹⁶) and P_hi by 0. The float64 barrier of main changes P_lo by 2.5×10⁻⁶ under the same move, and P_hi by 4.5×10⁻¹⁰. The note says "agree to about 10⁻¹⁵ relative", not "the same bits".

**Selftest** (`--selftest`, exit 0) has a fourth check, "platform independence": the 8-term problem again with T's entries moved by 10⁻¹⁶, P_lo and P_hi must change by at most 10⁻¹². Its mutation `--mutate=f64data` (the barrier's data G·T, H·T rounded to float64) must fail it.

| selftest | before | now |
|---|---|---|
| separable problem, within | 3.3×10⁻¹⁰ | 3.3×10⁻¹⁰ (P_hi; P_lo 2.0×10⁻¹¹) |
| Chebyshev T₁₀, within | 2.4×10⁻⁸ win2, 2.2×10⁻⁸ macOS | **3.3×10⁻¹¹** (P_hi 1.2×10⁻¹¹) |
| 8-term density, bracket | 1.9×10⁻⁴ | **3.3×10⁻⁶** |
| moved T, change of P_lo / P_hi | – | 1.1×10⁻¹⁶ / 0; `f64data`: 7.2×10⁻⁶ / 5.4×10⁻¹⁰ |
| `radius`, `noproj`, `dual`, `f64data` | exit 1, 1, 1 | exit 1, 1, 1, 1 |

The three CI systems print the same three planted-problem lines in both runs (the margins above, "P in [3.349527, 3.349538]"; run 2 has the same md5 of them on all three), except the moved-T line, whose change is 0, 2.2×10⁻¹⁶ or 4.4×10⁻¹⁶. The `f64data` run fails on all three, with P_lo moving by 8.2×10⁻⁸ and 5.9×10⁻⁶ (ubuntu, runs 1 and 2), 3.1×10⁻⁶ (macOS) and 3.3×10⁻⁶ (Windows): float64 data is platform noise, and moves between runs on one OS, 8×10⁴ to 6×10⁶ times the bar.

**The peak stage on win2** (`peak`, exit 0, 1540 s; the optimizations take 1072 s against 1003 s with the float64 barrier):

- With OpenBLAS's default kernel and with `OPENBLAS_CORETYPE=Haswell`, `peak_plants.json` is **equal in every field but the timings** (36 of 2808 floats differ, all `seconds`).
- `--mutate=scale` is unchanged: P/P_own 0.691–0.697, P0 fails everywhere, exit 1.
- Against the float64 barrier the table moves only in P_lo's third decimal: arcjump at 0.99 and 1.01, n = 23 (4.410–4.413 → 4.413; 3.830–3.831 → 3.831), arcjump at 1.00, n = 23 (4.088–4.089 → 4.089), chord2 / own at 1.00, n = 23 (0.923 → 0.924), arcjump at 1.00, n = 31 (4.392–4.404 → 4.395–4.404), and the arc and ρ cells that follow from them. P0 0.922–0.929, ρ 1.45–1.82 and χ ≤ 0.999999999 hold.
- P_gap runs from **2.2×10⁻⁷** to 6.8×10⁻³ (it was 3.3×10⁻⁵ to 6.8×10⁻³). The largest, arcjump at n = 31 (5×10⁻³ to 7×10⁻³), does not move, so it is not float noise; the barrier's own gap is 10⁻⁹, so what is left is the dual's projection (not tested here).

**Requoted as single values** (notes/PADE_FAR_END.md 9.3–9.5): P_gap's lower end 2.2×10⁻⁷; the Chebyshev margin 3.3×10⁻¹¹; the P_lo-dependent cells above, now the same on both machines at three decimals if the Mac agrees to 10⁻¹². The paragraph on the two machines' values is gone; 9.4 lists the added fourth check (marked as added after the first runs) and `f64data`. `check_numbers.py` 2423 of 2423 (`--selftest` exit 0), `check_links.py` 1290 links, 0 broken, `check_la_sites.py` 0 left, 0 stale (the whitening SVD's reason now says that the barrier is in double-double).

**For the Mac side.** Please run `python3 solver/inner_amp/pade_twin_peak.py --selftest` and `--selftest --mutate=f64data` (must exit 0 and 1), then `peak OUT` (about 25 min), and compare with `I1167-win2/pade/tools/compare_peak.py new_default/peak_plants.json OUT/peak_plants.json`. The criterion, written before your run: every P_lo, P_hi, τ and χ within 10⁻¹² relative and every gap within 10⁻¹³ absolute; the script exits 1 otherwise. It exits 0 for win2's default against Haswell, 1 against the float64-barrier output (172 fields) and 1 on a copy with one P_lo moved by 2×10⁻⁹ (the control, `tools/compare_control.py`). The note's "one value on every machine" stands only if yours exits 0.

**New step in `bits.yml`**: "pade_twin_peak selftest and its mutations" runs the selftest and the four mutations on three OSes (167 s ubuntu, 184 s Windows, 310 s macOS).
