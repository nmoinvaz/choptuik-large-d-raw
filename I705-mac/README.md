# I705-mac: the real S₁ twins in the arc classes with the zero located (#705)

Machine: mac (the coordinator's Apple M5 Mac), at most two processes, each under `nice -n 10` and single-threaded.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/705

Code: `solver/inner_amp/pade_twin_arcz.py` (branch `wip/i705-arcs` of nmoinvaz/choptuik-large-d), with its criteria
frozen in `FROZEN` at b470202d. This README was written and pushed before the control and real stages were first run.
Python 3.14.7, mpmath 1.3.0 (python backend).

The script reuses, unchanged:

- #702's zero locator: `pade_twin_near.locate_complex` on the log of `pade_twin_near.l2_fit` at M = 20, from x_ref and
  from the target's [11/11] Padé zero (`pade_twin_near.pade_zero`), the lower l2 kept (notes/PADE_FAR_END.md §13.1).
- #703's bases and plants with a given zero: `pade_second_zero.zbasis` (#684's `end_basis` with the zero factor at a
  given zero, or none) and `pade_second_zero.rezero` on `pade_farend.FarPlant` (c_m refitted to the real σ₀–σ₁₂).
- #672's fits, sizes and C1: `pade_twin_size.scan` (weights 1/err_k with the measured errors, M_min, M_lo, n = 23, fits
  at 150 digits checked at 250, C1 as amended at M = n).

New in it: `ClassZeroBasis`, a class's moments kept at 150 digits with the zero factor applied per call (#702's
`ZeroBasis` for any class), `locate_zero`, #702's zero branch of `pade_twin_near.locate` on that basis, and the stages.

## Frozen criteria

| check | criterion |
|---|---|
| classes | judged: the stepped arc (`arc`, FarArc with w = 1, 2, 1, 2) and the smooth arc (`smooth`, w = 1), P0 to κ⋆, ex = β − 1, exact moments, as #684's kstar. Reference: #702's chord class |
| variants | judged, per class and node: *zfit*, the zero factor at the zero located in that class by l2 at M = 20; *nozero*, no zero factor. Context: *kstar* (zero at x_ref), *zchord* (zero at #702's chord-located zero ZLOC), *zpade* (zero at the real [11/11] Padé zero nearest x_ref), and the judged variants with the errors widened to the strings' rounding (#683) |
| locator | #702's, in the class's basis: log l2 of the least-squares twin at M = 20 minimised by Nelder–Mead in offsets z = centre + scale (p + iq), scale 0.01, rounds re-centred with scale / 100 until a round gains < 10⁻³ or scale < 10⁻²⁰; from x_ref and from the target's [11/11] Padé zero, the lower l2 kept |
| Z1, planted (control stage) | per class and node, the class's plant (arcjump for the stepped arc, arc for the smooth arc) with its zero at x_ref + 0.003 + 0.002i, c_m fitted to the real σ₀–σ₁₂: (a) refitted in its own basis at its own M, χ ≤ 10⁻³⁰; (b) the locator in the class, started as for zfit, returns the plant's zero within 10⁻⁴ |
| C0 (control stage) | per class and node, the class's plant of each non-located variant (nozero, kstar, zchord, zpade) refitted in the variant's basis at its own M: χ ≤ 10⁻³⁰ |
| C0 at the located zero (real stage) | per class and node, the class's plant with its zero at the zero located on the real series, refitted in that basis at its own M: χ ≤ 10⁻³⁰. A failure is reported, and that class's zfit is not judged |
| gate | a class's real stage runs only if its Z1(a), Z1(b) and every C0 pass at every node |
| R0, the reference (real stage) | the locator in the chord class returns #702's zfit zero (ZLOC, `I702-mac/real.json`) within 10⁻⁸ at every node, and the chord zfit and nozero χ at 22 terms are within 10⁻⁶ relative of #702's. If R0 fails, the arc results are reported as a discrepancy and not judged |
| C1 | #672's amended C1 on every scan. If it fires on real data, the work stops |
| C2 | kstar reproduces #672 in each arc class (M_min = 23, χ at 22 terms within 10⁻³ relative), and zchord reproduces #703's χ at 22 terms at ZLOC within 10⁻⁶ relative (`I703-mac/control.json`, raw 3a52690). A failure is a discrepancy, reported |
| control mutations | `control --mutate=zero` moves the zero of every basis that has one by +0.01: Z1(a) and every C0 with a zero factor must fail, and every C0 without one must pass. `control --mutate=locate` makes the locator return its first start, x_ref, unsearched: Z1(b) must fail at every node and class. Each run exits 1 |
| real mutations | `real --mutate=c1dup` (#672) replaces column n − 1 of the 250-digit bases by column n − 2 on every scan of the real stage, with zfit at the zeros located there (`real.json`): the amended C1 must fire on every scan with M_min = n, and pass on every scan with M_min < n. `real --mutate=locate`: R0 with the locator unsearched must fail at every node. Each run exits 1 |
| selftest | `ClassZeroBasis` equals `pade_second_zero.zbasis` bit for bit in the chord, stepped-arc and smooth-arc classes, at ZLOC and with no zero, and equals `pade_twin_near.ZeroBasis` (#702's locator basis) bit for bit at M = 20 in the chord class. `--selftest --mutate=basis` (one moment times 1 + 10⁻³⁰) must fail it. No twin is fitted |
| fits | a (variant, class) fits if M_min ≤ 20 at all three nodes |
| verdict | per class: a short real twin with the zero located exists if zfit fits (with Z1 and its C0 passed), and one without a zero factor if nozero fits. If neither fits, the class has no twin of 20 terms with the zero located or removed. l2 at 20 terms over √23 at the located zero is reported: above 1, no 20-term twin in that basis has χ ≤ 1 |
| context | χ at M = 20–22 and l2 at M = 20 per scan; the located zero against ZLOC and the Padé zero, and the two starts' agreement; Z1's plant in its class's kstar basis (x_ref). Reported, not judged |

## Seen before the freeze, and disclosed

- One timing check, before the script was written, fitted the real series at ω∞ in the stepped-arc basis with the zero
  at ZLOC at M = 20. It gave l2 = 36318.46, #703's value (`I703-mac/control.json`). No zero was located in an arc
  class, and no twin of this task was fitted to a plant or to the real series, before the freeze.
- The selftest and its mutation ran during development (PASS, and FAIL under `--mutate=basis`). They fit nothing.

## Files

Each stage writes `<stage>[_mutate_<m>].log` and `.json`; each `.stdout` file is a run's terminal output and ends with
the exit code. All runs on 2026-12-18 (UTC):

| run | code | UTC | exit |
|---|---|---|---|
| `--selftest` (`selftest.log`) | b470202d | 19:58 | 0 |
| `--selftest --mutate=basis` (`selftest_mutate_basis.log`) | b470202d | 19:58 | 1, fires |
| `control` | b470202d | 19:58–20:37 | 0 |
| `control --mutate=zero` | b470202d | 19:58–19:59 | 1, fires as frozen |
| `control --mutate=locate` | b470202d | 19:59 | 1, fires as frozen |
| `real` | b470202d | 20:38–20:48 | 0 |
| `real --mutate=locate` | a394083c | 20:49 | 1, fires as frozen |
| `real --mutate=c1dup` (reads `real.json`) | a394083c | 20:49–20:50 | 1, fires as frozen |

a394083c changes no criterion. It takes the locator's distances at the plants' 60 digits: in `real.log` the R0 line at
ω/ω∞ = 0.99 reads 1.7×10⁻¹⁶ because that difference was taken at mpmath's default 15 digits, before the first plant set
60. From the 60-digit parts stored in `real.json` (`located.chord`) the chord zeros lie 3.0×10⁻⁴⁰, 4.5×10⁻⁴⁰ and
1.7×10⁻⁴⁰ from #702's 40-digit strings. The other nodes' R0 lines and every Z1(b) distance were already taken at 60
digits.

The verdict (`real.log`, last lines; `real.json`, `classes`): in both arc classes zfit and nozero have M_min = 23 at
every node, so neither class has a twin of 20 terms with the zero located or removed. The write-up is
notes/PADE_FAR_END.md §14.7 of nmoinvaz/choptuik-large-d.
