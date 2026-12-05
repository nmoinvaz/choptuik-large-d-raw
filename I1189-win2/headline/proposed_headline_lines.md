# Lines changed by the headline patch (`20669afa..03adcc48`): Delta_inf = 1.6438937454 +- 3.0e-9

Each block gives the old lines (`-`) and the new lines (`+`) of one hunk, with their line numbers in the old and the new file.
In the SVG files a line is shown as the changed piece with 30 characters about it (the lines are long).

35 files, 125 hunks.

## README.md (16 hunks)

old 7, new 7:

```diff
-- **Physics:** [*Choptuik's echo period and critical exponent at large dimension: evidence for Δ∞ = 1.643893746 and an
+- **Physics:** [*Choptuik's echo period and critical exponent at large dimension: evidence for Δ∞ = 1.643893745 and an
```

old 21, new 21:

```diff
-- If Δ is analytic in 1/D, its limit is Δ∞ = 1.643893746 ± 1.5×10⁻⁸. That is finite, against the published
+- If Δ is analytic in 1/D, its limit is Δ∞ = 1.6438937454 ± 3.0×10⁻⁹. That is finite, against the published
```

old 95, new 95:

```diff
-| The limit of Δ | Δ∞ = 1.643893746 ± 1.5×10⁻⁸ | conditional on Δ analytic in 1/D | the spread of 48 fit choices, corrected by a planted-truth test | [Is the period analytic in 1/D?](#is-the-period-analytic-in-1d) |
+| The limit of Δ | Δ∞ = 1.6438937454 ± 3.0×10⁻⁹ | conditional on Δ analytic in 1/D | the spread of 48 fit choices, corrected by a planted-truth test; an estimator range, not a bound | [Is the period analytic in 1/D?](#is-the-period-analytic-in-1d) |
```

old 335, new 335:

```diff
-\Delta_\infty = 1.643893746 \pm 0.000000015,
+\Delta_\infty = 1.6438937454 \pm 0.0000000030,
```

old 337, new 337:

```diff
-\omega_\infty = \frac{2\pi}{\Delta_\infty} = 3.82213590 \pm 0.00000004,
+\omega_\infty = \frac{2\pi}{\Delta_\infty} = 3.822135904 \pm 0.000000007,
```

old 494, new 494:

```diff
-| ∞ | 1.643893746 ± 0.000000015 | 1/2 (free fits: to about 5×10⁻⁷) |
+| ∞ | 1.6438937454 ± 0.0000000030 | 1/2 (free fits: to about 5×10⁻⁷) |
```

old 777-780, new 777-780:

```diff
-- **How good the values are.** Δ is computed at 1199 points from D = 8.25 to 67.77.
-  The 857 points up to D = 61.03 fit smooth curves to about 4×10⁻¹⁵ (degree 18–20 on D ≤ 60.1), not 10⁻²⁰, with an
-  estimated error per point of 10⁻¹⁶ to a few 10⁻¹⁵. The 342 above them, from the continuation toward D = 70, are not
-  used in the fits.
+- **How good the values are.** Δ is computed at 1199 points from D = 8.25 to 67.77. The 857 points up to D = 61.03 fit
+  smooth curves to about 4×10⁻¹⁵ (degree 18–20 on D ≤ 60.1), not 10⁻²⁰, with an estimated error per point of 10⁻¹⁶ to a
+  few 10⁻¹⁵. The 342 above them, from the continuation toward D = 70, carry up to 2×10⁻¹⁵ and enter only the 48 fits of
+  Δ∞ ([below](#is-the-period-analytic-in-1d)), not these smooth-curve fits.
```

old 806, new 806-807:

```diff
-degree-18 fit on D ≤ 60.1 (checks table above).
+degree-18 fit on D ≤ 60.1 (checks table above). The 342 points above D = 61.03 are not held out: they enter the 48 fits
+of Δ∞ below.
```

old 825-827, new 826-829:

```diff
-  degree-16 series does not degrade the prediction (1.2–3.2×10⁻¹³ at D = 60) and keeps the limit within the quoted bar
-  (1.643893736 to 1.643893754). The term's coefficient is not determined, since $`D^{-1/2}`$ gets 3×10⁻⁵ at degree 14
-  and 6×10⁻⁷ at degree 16 (`hp/dd_fits_mp.py 10 45 --clean --mixed --dmax=60.1`).
+  degree-16 series does not degrade the prediction (1.2–3.2×10⁻¹³ at D = 60) and keeps the limit within 1×10⁻⁸ of the
+  quoted value (1.643893736 to 1.643893754; these fits end at D = 45, so they are not held to the bar of the fits to D =
+  67.77). The term's coefficient is not determined, since $`D^{-1/2}`$ gets 3×10⁻⁵ at degree 14 and 6×10⁻⁷ at degree 16
+  (`hp/dd_fits_mp.py 10 45 --clean --mixed --dmax=60.1`).
```

old 838-841, new 840-843:

```diff
-the noise), the lower and upper fit ends (D ≥ 10, 12, 15; D ≤ 60.1, 61.03) and cleaning on or off. Over them the limit
-ranges over 1.643893744–1.643893763 (`hp/dinf_budget.py`), centred on 1.643893754. Fitting on D ≤ 45 alone pins it only
-to 2.5×10⁻⁷. In synthetic data with a known limit (below) that centre comes out 0.8×10⁻⁸ too high every time, so the
-quoted value is the centre less 0.8×10⁻⁸:
+the noise), the lower and upper fit ends (D ≥ 10, 12, 15; D ≤ 65.0, 67.77) and cleaning on or off. Over them the limit
+ranges over 1.6438937450–1.6438937506 (`hp/dinf_budget.py`), centred on 1.6438937478. Fitting on D ≤ 45 alone pins it
+only to 2.5×10⁻⁷. In synthetic data with a known limit (below) that centre comes out 1.7–2.6×10⁻⁹ too high, 2.4×10⁻⁹ on
+average, so the quoted value is the centre less 2.4×10⁻⁹:
```

old 844, new 846:

```diff
-\Delta_\infty = 1.643893746 \pm 0.000000015 .
+\Delta_\infty = 1.6438937454 \pm 0.0000000030 .
```

old 848-850, new 850-855:

```diff
-and the whole 48-fit range except its top 2×10⁻⁹, which comes from an under-resolved fit. An independent review
-([notes/NUMERICS_REVIEW.md](notes/NUMERICS_REVIEW.md)) found it fragile. Other reasonable rules for choosing the fits,
-or removing the 168 points the runs themselves flag, widen it to 0.7–1×10⁻⁷.
+and the 48-fit range except its top 2.2×10⁻⁹, which is one fit: 1/(D-2) at degree 18 on D ≥ 10, D ≤ 65.0, uncleaned,
+the lower of the two degrees used, which the next degree moves by 4.6×10⁻⁹. Its size is set by the length of the fitted
+window: the same kind of 24 fits spread 1.2×10⁻⁸ on D ≤ 61.03, 5.5×10⁻⁹ on D ≤ 65.0 and 2.3×10⁻⁹ on D ≤ 67.77. Other
+reasonable rules for choosing the fits, or removing the 168 points the runs themselves flag, widened the bar of the fits
+on D ≤ 61.03 to 0.7–1×10⁻⁷ ([notes/NUMERICS_REVIEW.md](notes/NUMERICS_REVIEW.md) found it fragile); they have not been
+run on the window to D = 67.77.
```

old 860-870, new 865-889:

```diff
-A planted-truth test checks that bar ([`hp/planted_dinf.py`](hp/planted_dinf.py), log in
-[`hp/data/planted_dinf.log`](hp/data/planted_dinf.log)). Synthetic Δ(D) with a known limit was put on the real D grid,
-with noise and junk points like the real ones. Five extra structures were added, from a pole far away to a complex pole
-pair and a log branch point near the data, plus one term outside the fitted model class. All six went through exactly
-the same 48-fit procedure, and in all six the known limit lands inside the reported range. The range's centre sits
-0.79–0.88×10⁻⁸ above it every time, which is the correction applied above. A second test with a truth not made by the
-fitting code (the rational formula, carrying the real data's residual pattern) finds the same offset, 0.78×10⁻⁸
-([`hp/review/rv2_planted.py`](hp/review/rv2_planted.py)).
-
-One of the pre-set criteria failed in every case. The cleaning step missed one of the 20 planted junk points, the one
-placed at its 10⁻¹⁵ threshold. That is a limit of the cleaning, not of the bar.
+A planted-truth test checks that bar ([`hp/planted_dinf_w67.py`](hp/planted_dinf_w67.py), result in
+[`hp/data/planted_dinf_w67.json`](hp/data/planted_dinf_w67.json), notes in
+[notes/DINF_WINDOW.md](notes/DINF_WINDOW.md)). Synthetic Δ(D) with a known limit was put on the real D grid, the 1199
+points, with noise and junk points like the real ones. Five extra structures were added, from a pole far away to a
+complex pole pair and a log branch point near the data, plus one term outside the fitted model class. All six plants
+(these five and a plain one) went through exactly the same 48-fit procedure, with the pass rules written before the
+first run. One seed set the correction and the bar. In the five plants inside the model class the range's centre sits
+1.7–2.6×10⁻⁹ above the planted limit, 2.4×10⁻⁹ on average, which is the correction applied above. The bar is the larger
+of half the real range and the largest deviation from that average (7×10⁻¹⁰), rounded up to one figure. Two other seeds
+were held out, ten graded runs. In all ten the planted limit lies inside the range and the corrected centre lies within
+the bar of it, at most 8.6×10⁻¹⁰ away. The four controls fire: the same runs graded against a limit shifted by two bars
+and against a tenth of the bar, a grid with one row more, and the plant outside the model class at 10⁻³, which the bar
+does not cover.
+
+A second test with a truth not made by the fitting code (the rational formula, with the real data's residual pattern,
+with independent noise per band, and with a coherent 3×10⁻¹⁵ added above D = 60.1) puts the planted limit inside the
+range in all three, with the centre 3.4×10⁻⁹, −1.6×10⁻¹⁰ and +5×10⁻¹¹ above it
+([`hp/review/rv2_planted.py`](hp/review/rv2_planted.py) with `--window=67.767091`). The corrected value is within the
+bar of the planted limit in all three, the worst by 2.6×10⁻⁹. The margin is thin, and the offset depends on the noise
+structure: the first plant would fall outside the bar without the correction. The bar is conditional on the points above
+D = 60.1 being good to about 3×10⁻¹⁵, since a coherent error ten times larger puts the centre 1.8×10⁻⁸ below the planted
+limit.
+
+The junk criterion, which is not part of the pass rule, holds in one of the three seeds. The cleaning step misses the
+one planted junk point placed at its 10⁻¹⁵ threshold in the other two. That is a limit of the cleaning, not of the bar.
```

old 888, new 907:

```diff
-  value lies inside the bar of the D ≤ 61 fits.
+  value lies inside the bar of the D ≤ 67.77 fits.
```

old 1459, new 1478:

```diff
-2.4×10⁻⁹ relative. The proof is computer-assisted in ball arithmetic:
+2.8×10⁻⁹ relative. The proof is computer-assisted in ball arithmetic:
```

old 1714, new 1733:

```diff
-  solutions, and their value, 1.643893746, lies inside it.
+  solutions, and their value, 1.6438937454, lies inside it.
```

## check_numbers.py (14 hunks)

old 125, new 125:

```diff
-           ("README.md", "The 857 points up to D = 61.03 fit smooth")]
+           ("README.md", "The 857 points up to D = 61.03 fit")]
```

old 979-981, new 979-982:

```diff
-DINF, BAR = 1.643893746, 1.5e-8
-RANGE = (1.643893744, 1.643893763)
-BIAS = 0.8e-8   # the correction applied to the centre of the 48-fit range (README, "Is the period analytic in 1/D?")
+DINF, BAR = 1.6438937454, 3.0e-9
+RANGE = (1.6438937450, 1.6438937506)   # the 48 fits of the window to D 67.767091 (hp/data/planted_dinf_w67.json, "real")
+BIAS = 2.405e-9   # the correction applied to the centre of the 48-fit range (README, "Is the period analytic in 1/D?"): the planted test's o
+W67 = "hp/data/planted_dinf_w67.json"
```

old 985-990, new 986-993:

```diff
-    """Centre minus planted limit, from the repository's planted test (T1-T6) and the review's independent one (N1-N3)."""
-    rep = [float(m.group(1)) for m in re.finditer(r"centre off by ([0-9.e+-]+)",
-                                                   open(os.path.join(ROOT, "hp/data/planted_dinf.log")).read())]
-    rev = {m.group(1): float(m.group(2)) for m in re.finditer(r"^(N[0-9]) .*?centre off by ([0-9.e+-]+)",
-                                                             open(os.path.join(ROOT, "hp/review/rv2_planted.log")).read(), re.M)}
-    return rep, rev
+    """Centre minus planted limit at the window to D 67.767091: seed 1 of the plants T1-T5 (hp/data/planted_dinf_w67.json), the
+    independent test's N1-N3 (hp/review/rv2_planted_w67.log), and the largest |centre - o - L| of the ten held-out runs."""
+    t = json.load(open(os.path.join(ROOT, W67)))
+    rep = [t["runs"][f"T{i}_s1"]["centre_minus_L"] for i in range(1, 6)]
+    held = max(abs(t["runs"][f"T{i}_s{s}"]["centre_minus_L"] - t["o"]) for i in range(1, 6) for s in (2, 3))
+    log = open(os.path.join(ROOT, "hp/review/rv2_planted_w67.log"), encoding="utf-8").read()
+    rev = {m.group(1): float(m.group(2)) for m in re.finditer(r"^(N[0-9]) .*?centre off by ([+-][0-9.e+-]+);", log, re.M)}
+    return rep, rev, held
```

old 995-1002, new 998-1003:

```diff
-    """Delta_inf is the centre of the 48-fit range less the planted-truth offset; the bar contains the fit range but its
-    top 2e-9 and every graded plant; every quote of Delta_inf in the README and the papers carries the same value and bar."""
-    rep, rev = planted_offsets()
-    # the 48-fit range to 11 digits, as the review's independent refit prints it (the quoted selection: factor 2.5, two
-    # lowest degrees); the full mode below recomputes the 9-digit RANGE with the repository's own code
-    m = re.search(r"factor\s+2\.5\s+lowest 2\s+48 fits\s+([0-9.]+) \.\. ([0-9.]+)",
-                  open(os.path.join(ROOT, "hp/review/rv2_fits_rules.log")).read())
-    lo, hi = float(m.group(1)), float(m.group(2))
+    """Delta_inf is the centre of the 48-fit range (the fits to D <= 65.0 and 67.767091) less the planted-truth offset o of
+    hp/planted_dinf_w67.py; the bar B holds every graded plant (T1-T5, the independent test's N1-N3) and the fit range but its
+    top 2.2e-9; every quote of Delta_inf in the README and the papers carries the same value and bar."""
+    rep, rev, held = planted_offsets()
+    t = json.load(open(os.path.join(ROOT, W67)))
+    lo, hi = float(t["real"]["lo"]), float(t["real"]["hi"])
```

old 1004-1011, new 1005-1016:

```diff
-    readme = [("README.md", "1.643893744–1.643893763")]
-    items = [("fit range, low end", lo, RANGE[0], 1e-9, readme), ("fit range, high end", hi, RANGE[1], 1e-9, readme),
-             ("centre of the fit range", centre, 1.643893754, 1e-9, [("README.md", "centred on 1.643893754")]),
-             ("planted offset, repository test, lowest (7.85e-9: half-way, so a 2e-10 unit)", min(rep), 0.79e-8, 0.02e-8, [("README.md", "0.79–0.88×10⁻⁸")]),
-             ("planted offset, repository test, highest", max(rep), 0.88e-8, 0.01e-8, [("README.md", "0.79–0.88×10⁻⁸")]),
-             ("planted offset, independent test (N1)", rev["N1"], 0.78e-8, 0.01e-8, [("README.md", "0.78×10⁻⁸")]),
-             ("correction within the measured offsets", min(max(BIAS, min(rep + [rev["N1"]])), max(rep)), BIAS, 1e-12, []),
-             ("Delta_inf = centre less the correction", centre - BIAS, DINF, 1e-9, readme),
+    readme = [("README.md", "1.6438937450–1.6438937506")]
+    # the spread of the 24 fits of each upper end, the old window's (D <= 61.03) from the stored run of dinf_budget.py on it
+    old = float(re.search(r"D <= 61\.03 \(all data\)\s+24 fits:.*?spread ([0-9.e+-]+)",
+                          open(os.path.join(ROOT, "hp/data/loader_fix/R8_dinf_budget.log"), encoding="utf-8").read()).group(1))
+    items = [("fit range, low end", lo, RANGE[0], 1e-10, readme), ("fit range, high end", hi, RANGE[1], 1e-10, readme),
+             ("centre of the fit range", centre, 1.6438937478, 1e-10, [("README.md", "centred on 1.6438937478")]),
+             ("planted offset, seed 1, lowest of T1-T5", min(rep), 1.7e-9, 0.1e-9, [("README.md", "centre comes out 1.7–2.6×10⁻⁹ too high")]),
+             ("planted offset, seed 1, highest of T1-T5", max(rep), 2.6e-9, 0.1e-9, [("README.md", "centre comes out 1.7–2.6×10⁻⁹ too high")]),
+             ("correction o = the mean planted offset", t["o"], BIAS, 1e-12, [("README.md", "the centre less 2.4×10⁻⁹:")]),
+             ("correction, quoted", BIAS, 2.4e-9, 0.1e-9, [("README.md", "2.4×10⁻⁹ on")]),
+             ("correction within the measured offsets", min(max(BIAS, min(rep)), max(rep)), BIAS, 1e-12, []),
+             ("Delta_inf = centre less the correction", centre - BIAS, DINF, 1e-10, readme),
```

old 1013-1017, new 1018-1032:

```diff
-             ("fit range above the bar (quoted 2e-9)", RANGE[1] - (DINF + BAR), 2e-9, 1e-9, []),
-             ("bar contains every graded plant", max(BAR, max(abs(o - BIAS) for o in rep + [rev[k] for k in ("N1", "N2", "N3")])),
-              BAR, 1e-12, [])]
-    pat = re.compile(r"1\.643893746\s*(?:±|\\pm)\s*([0-9.]+)(?:\s*(?:×|\\times)\s*10\^?\{?([⁻\-−]?[0-9⁰¹²³⁴⁵⁶⁷⁸⁹]+)\}?)?")
-    old = re.compile(r"1\.64389375\s*(?:±|\\pm)")
+             ("fit range above the bar (quoted 2.2e-9)", RANGE[1] - (DINF + BAR), 2.2e-9, 0.1e-9, [("README.md", "except its top 2.2×10⁻⁹")]),
+             ("bar contains every graded plant", max(BAR, max(abs(o - BIAS) for o in rep + [rev[k] for k in ("N1", "N2", "N3")])), BAR, 1e-12, []),
+             ("largest deviation of the seed-1 offsets from o", max(abs(o - BIAS) for o in rep), 7e-10, 1e-10, [("README.md", "(7×10⁻¹⁰), rounded up to one figure")]),
+             ("largest |centre - o - L| of the ten held-out runs", held, 8.6e-10, 0.1e-10, [("README.md", "at most 8.6×10⁻¹⁰ away")]),
+             ("independent test N1: centre about the planted limit", rev["N1"], 3.4e-9, 0.1e-9, [("README.md", "3.4×10⁻⁹, −1.6×10⁻¹⁰ and +5×10⁻¹¹ above it")]),
+             ("independent test N2", rev["N2"], -1.6e-10, 0.1e-10, [("README.md", "3.4×10⁻⁹, −1.6×10⁻¹⁰ and +5×10⁻¹¹ above it")]),
+             ("independent test N3", rev["N3"], 5e-11, 1e-11, [("README.md", "3.4×10⁻⁹, −1.6×10⁻¹⁰ and +5×10⁻¹¹ above it")]),
+             ("independent test: the worst |centre - o - L| of N1-N3", max(abs(rev[k] - BIAS) for k in ("N1", "N2", "N3")), 2.6e-9, 0.1e-9,
+              [("README.md", "the worst by 2.6×10⁻⁹")]),
+             ("independent test N4 (ten times N3's error): centre below the planted limit", -rev["N4"], 1.8e-8, 0.1e-8, [("README.md", "puts the centre 1.8×10⁻⁸ below the")]),
+             ("spread of the 24 fits of upper end D <= 61.03", old, 1.2e-8, 0.1e-8, [("README.md", "spread 1.2×10⁻⁸ on D ≤ 61.03")]),
+             ("spread of the 24 fits of upper end D <= 65.0", t["real"]["spread_65.0"], 5.5e-9, 0.1e-9, [("README.md", "5.5×10⁻⁹ on D ≤ 65.0")]),
+             ("spread of the 24 fits of upper end D <= 67.767091", t["real"]["spread_67.767091"], 2.3e-9, 0.1e-9, [("README.md", "2.3×10⁻⁹ on D ≤ 67.77")])]
+    pat = re.compile(r"1\.6438937454\s*(?:±|\\pm)\s*([0-9.]+)(?:\s*(?:×|\\times)\s*10\^?\{?([⁻\-−]?[0-9⁰¹²³⁴⁵⁶⁷⁸⁹]+)\}?)?")
+    old_q = re.compile(r"1\.64389375\s*(?:±|\\pm)|1\.643893746")
```

old 1023, new 1038:

```diff
-        items.append((f"old quote 1.64389375 ± left in {doc}", len(old.findall(DOCS[doc])), 0, 1, []))
+        items.append((f"old quote (1.64389375 ± or 1.643893746) left in {doc}", len(old_q.findall(DOCS[doc])), 0, 1, []))
```

old 1121-1122, new 1136-1140:

```diff
-    items = [("omega_inf = 2 pi / Delta_inf", w, 3.82213590, 1e-8, [("README.md", "3.82213590")])]
-    pat = re.compile(r"3\.82213590\s*(?:±|\\pm)\s*([0-9.]+)(?:\s*(?:×|\\times)\s*10\^?\{?([⁻\-−]?[0-9⁰¹²³⁴⁵⁶⁷⁸⁹]+)\}?)?")
+    ref = 2 * math.pi / 1.64389375   # the codes' reference value (README Theorem A(M = 1), paper/math Section numbers)
+    items = [("omega_inf = 2 pi / Delta_inf", w, 3.822135904, 1e-9, [("README.md", "3.822135904")]),
+             ("the codes' reference 2 pi / 1.64389375 differs from 2 pi / Delta_inf by (relative)", abs(ref - w) / w, 2.8e-9, 0.1e-9,
+              [("README.md", "2.8×10⁻⁹ relative."), ("paper/math/main.tex", "$2\\pi/\\Dinf$ by $2.8\\times10^{-9}$ relative)")])]
+    pat = re.compile(r"3\.822135904\s*(?:±|\\pm)\s*([0-9.]+)(?:\s*(?:×|\\times)\s*10\^?\{?([⁻\-−]?[0-9⁰¹²³⁴⁵⁶⁷⁸⁹]+)\}?)?")
```

old 1140, new 1158:

```diff
-    range the headline gives with the finite-D value 1.643893746 (dinf_quotes): Delta = 1.643893746 / (omega* / omega_inf)."""
+    range the headline gives with the finite-D value 1.6438937454 (dinf_quotes): Delta = 1.6438937454 / (omega* / omega_inf)."""
```

old 3307, new 3325:

```diff
-            ("the limit inside Delta_inf's bar (1 = yes)", int(abs(val(lim) - 1.643893746) <= 1.5e-8), 1, 1, t_lim),
+            ("the limit inside Delta_inf's bar (1 = yes)", int(abs(val(lim) - DINF) <= BAR), 1, 1, t_lim),
```

old 3399, new 3417:

```diff
-            ("inside the D <= 61 bar (1 = yes)", int(abs(float(j20["Delta_inf"]) - DINF) <= BAR), 1, 1, t_dinf),
+            ("inside the D <= 67.77 bar (1 = yes)", int(abs(float(j20["Delta_inf"]) - DINF) <= BAR), 1, 1, t_dinf),
```

old 4635, new 4653:

```diff
-    rows = B.grid(pts, sorted(pts), verbose=False, dmaxes=(60.1, 61.03))
+    rows = B.grid(pts, sorted(pts), verbose=False, dmaxes=B.UPPERS[B.DSNAP])
```

old 4636-4635, new 4655-4656:

```diff
+    top = max((r for r in rows if r[7] and r[0] > 50), key=lambda r: r[5])
+    nxt = [r for r in rows if r[:4] == top[:4] and r[4] == top[4] + 2][0]
```

old 4638-4639, new 4658-4663:

```diff
-            ("lowest limit", float(lo), RANGE[0], 1e-9, []),
-            ("highest limit", float(hi), RANGE[1], 1e-9, [])]
+            ("lowest limit", float(lo), RANGE[0], 1e-10, []),
+            ("highest limit", float(hi), RANGE[1], 1e-10, []),
+            ("the highest fit is 1/(D-2), degree 18, D >= 10, D <= 65.0, uncleaned (1 = yes)",
+             int((top[0], top[1], top[2], top[3], top[4]) == (65.0, 10, False, "1/n", 18)), 1, 1,
+             [("README.md", "1/(D-2) at degree 18 on D ≥ 10, D ≤ 65.0, uncleaned")]),
+            ("the next degree moves the highest fit by", float(top[5] - nxt[5]), 4.6e-9, 0.1e-9, [("README.md", "next degree moves by 4.6×10⁻⁹")])]
```

## hp/dinf_budget.py (11 hunks)

old 4, new 4-5:

```diff
-    python3 dinf_budget.py            (about 3-6 minutes; nothing is written)
+    python3 dinf_budget.py                 (about 3-6 minutes; nothing is written)
+    python3 dinf_budget.py --dsnap=61.03   the old window of the rows (the 1.5e-8 bar of before 2026-12-05)
```

old 7, new 8:

```diff
-upper end / data snapshot (D <= 45, 60.1, 61.03) x cleaning (dd_fits_mp.clean on / off). Each fit is the same
+upper end / data snapshot (D <= 45, 65.0, 67.767091; with --dsnap=61.03: 45, 60.1, 61.03) x cleaning (dd_fits_mp.clean on / off). Each fit is the same
```

old 30, new 31-33:

```diff
-DSNAP = 61.03          # upper end of the data snapshot: no fit reads a row above it
+DSNAP_OLD = 61.03      # the old window's end: the 857 rows the bar of 1.5e-8 was derived on (hp/planted_dinf.py)
+DSNAP = 67.767091      # upper end of the data snapshot: no fit reads a row above it (the 1199 rows of the bar of 3.0e-9, #1189)
+UPPERS = {DSNAP_OLD: (60.1, DSNAP_OLD), DSNAP: (65.0, DSNAP)}   # the two upper ends of the 48 fits, per snapshot
```

old 36-37, new 39-41:

```diff
-    DSNAP must not change it. main() here and planted_dinf.py both take their rows from this function. dsnap moves the end
-    (planted_dinf_w67.py, the window to D 67.767091, #1189)."""
+    DSNAP must not change it. main() here and the planted tests take their rows from this function. dsnap moves the end:
+    planted_dinf.py passes DSNAP_OLD (its logged grid is the 857 rows of D <= 61.03), planted_dinf_w67.py and the default
+    are the window to D 67.767091 (#1189)."""
```

old 69, new 73-76:

```diff
-    pts, allD = load_snapshot()
+    dsnap = float(next((a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--dsnap=")), DSNAP))
+    if dsnap not in UPPERS:
+        raise SystemExit(f"--dsnap must be one of {sorted(UPPERS)}")
+    pts, allD = load_snapshot(dsnap=dsnap)
```

old 76-77, new 83-84:

```diff
-    rows = grid(pts, allD, T0)
-    report(rows, T0)
+    rows = grid(pts, allD, T0, dmaxes=(45,) + UPPERS[dsnap])
+    report(rows, T0, dsnap)
```

old 80, new 87:

```diff
-def grid(pts, allD, T0=None, verbose=True, dmaxes=(45, 60.1, DSNAP)):
+def grid(pts, allD, T0=None, verbose=True, dmaxes=(45,) + UPPERS[DSNAP]):
```

old 107, new 114-115:

```diff
-    """The selection behind the quoted bar (README): the used fits on D <= 60.1 and 61.03, any cleaning, any Dmin."""
+    """The selection behind the quoted bar (README): the used fits on the two upper ends of the snapshot, any cleaning,
+    any Dmin."""
```

old 112, new 120-121:

```diff
-def report(rows, T0):
+def report(rows, T0, dsnap=DSNAP):
+    u1, u2 = UPPERS[dsnap]
```

old 118-122, new 127-131:

```diff
-                       ("D <= 60.1 snapshot", lambda r: r[0] == 60.1),
-                       ("D <= 61.03 (all data)", lambda r: r[0] == 61.03),
-                       ("D <= 61.03, cleaned", lambda r: r[0] == 61.03 and r[2]),
-                       ("D <= 61.03, cleaned, D >= 10", lambda r: r[0] == 61.03 and r[2] and r[1] == 10),
-                       ("D <= 60.1 and 61.03, any cleaning, any Dmin", lambda r: r[0] > 50),
+                       (f"D <= {u1} snapshot", lambda r: r[0] == u1),
+                       (f"D <= {u2} (all data)", lambda r: r[0] == u2),
+                       (f"D <= {u2}, cleaned", lambda r: r[0] == u2 and r[2]),
+                       (f"D <= {u2}, cleaned, D >= 10", lambda r: r[0] == u2 and r[2] and r[1] == 10),
+                       (f"D <= {u1} and {u2}, any cleaning, any Dmin", lambda r: r[0] > 50),
```

old 129-130, new 138-150:

```diff
-            print(f"  {label:42s} {len(L):3d} fits: {mp.nstr(min(L), 10)} .. {mp.nstr(max(L), 10)}   "
-                  f"spread {mp.nstr(max(L) - min(L), 2)}, centre {mp.nstr((max(L) + min(L)) / 2, 10)}")
+            print(f"  {label:42s} {len(L):3d} fits: {mp.nstr(min(L), 11, strip_zeros=False)} .. {mp.nstr(max(L), 11, strip_zeros=False)}   "
+                  f"spread {mp.nstr(max(L) - min(L), 2)}, centre {mp.nstr((max(L) + min(L)) / 2, 11, strip_zeros=False)}")
+    lo, hi, n = quoted(rows)
+    centre = (lo + hi) / 2
+    if dsnap == DSNAP:
+        # the quoted value: the centre less the correction of the planted-truth test at this window (planted_dinf_w67.py)
+        import json
+        t = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "planted_dinf_w67.json")))
+        o = mp.mpf(t["o"])
+        print(f"\nQuoted: the centre of the {n} fits {mp.nstr(centre, 11, strip_zeros=False)} less the planted-truth correction "
+              f"{mp.nstr(o, 4)} (hp/data/planted_dinf_w67.json) = {mp.nstr(centre - o, 11, strip_zeros=False)} +- {t['B']:.1e}")
+    else:
+        print(f"\nQuoted (the old bar): the centre {mp.nstr(centre, 10)} less 0.8e-8 = {mp.nstr(centre - mp.mpf('0.8e-8'), 10)} +- 1.5e-8")
```

## hp/dinf_check.py (3 hunks)

old 24, new 24-26:

```diff
-1.643893746 +- 1.5e-8, and a disagreement is reported, not fixed.
+1.6438937454 +- 3.0e-9, and a disagreement is reported, not fixed. The methods and their frozen criteria are those of #906:
+the plants are planted_dinf.py's, on the rows of D <= 61.03, and BAR_BST and BAR_AIC are the pass rules of that test, so
+the real value printed here is the estimate from those rows.
```

old 49-50, new 51-52:

```diff
-README = (mp.mpf("1.643893746"), mp.mpf("1.5e-8"))
-BAR_BST = mp.mpf("1.5e-8")
+README = (mp.mpf("1.6438937454"), mp.mpf("3.0e-9"))
+BAR_BST = mp.mpf("1.5e-8")      # the frozen pass rule of the #906 test on the rows of D <= 61.03
```

old 219, new 221:

```diff
-        print(f"against the README's {mp.nstr(README[0], 10)} +- {mp.nstr(README[1], 2)}: {mp.nstr(dev, 3)} "
+        print(f"against the README's {mp.nstr(README[0], 11)} +- {mp.nstr(README[1], 2)}: {mp.nstr(dev, 3)} "
```

## hp/error_methods.svg (1 hunks)

old 170, new 170:

```
- ...eight="normal">Δ∞ = 1.643893746 ± 1.5e-8,</text>...
+ ...eight="normal">Δ∞ = 1.6438937454 ± 3.0e-9,</text>...
```

## hp/fractional_powers.py (2 hunks)

old 69-68, new 70:

```diff
+# BAR is the bar of the 48 fits on D <= 60.1 and 61.03 (dinf_budget.py --dsnap=61.03), the window of every grid here
```

old 634-635, new 635-636:

```diff
-README_RANGE, README_CENTRE, README_TOL = (1.643893744, 1.643893763), 1.643893754, 1e-9  # README, 9 places
-README_Q = 1.643893746  # the quoted Delta_inf
+README_RANGE, README_CENTRE, README_TOL = (1.643893744, 1.643893763), 1.643893754, 1e-9  # the 48 fits on D <= 60.1 and 61.03, 9 places
+README_Q = 1.643893746  # the quoted Delta_inf of those fits (their centre less 0.8e-8)
```

## hp/planted_dinf.py (6 hunks)

old 2-3, new 2-4:

```diff
-"""Planted-truth test of the Delta_inf error bar (README: Delta_inf = 1.64389375 +- 1.5e-8, the range of the 48 fits
-of hp/dinf_budget.py on D <= 60.1 and 61.03).
+"""Planted-truth test of the Delta_inf error bar of the 48 fits of hp/dinf_budget.py on D <= 60.1 and 61.03
+(dinf_budget.py --dsnap=61.03; 1.64389375 +- 1.5e-8). The README's quoted bar is that of the window to D = 67.77, tested by
+planted_dinf_w67.py with the same plants and the same production path.
```

old 75-76, new 76-77:

```diff
-    got = grid_fingerprint(B.load_snapshot(real)[1])
-    base = B.load_snapshot(table)[1]
+    got = grid_fingerprint(B.load_snapshot(real, dsnap=B.DSNAP_OLD)[1])
+    base = B.load_snapshot(table, dsnap=B.DSNAP_OLD)[1]
```

old 84, new 85:

```diff
-             grid_fingerprint(B.load_snapshot({**table, B.DSNAP + 1: mp.mpf(0)})[1]) == (GRID_N, GRID_SHA))]
+             grid_fingerprint(B.load_snapshot({**table, B.DSNAP_OLD + 1: mp.mpf(0)}, dsnap=B.DSNAP_OLD)[1]) == (GRID_N, GRID_SHA))]
```

old 119-120, new 120-121:

```diff
-    real, allD = B.load_snapshot()
-    base = F.clean(real, [d for d in allD if 10 <= d <= B.DSNAP], verbose=False)
+    real, allD = B.load_snapshot(dsnap=B.DSNAP_OLD)
+    base = F.clean(real, [d for d in allD if 10 <= d <= B.DSNAP_OLD], verbose=False)
```

old 131, new 132:

```diff
-        kept = F.clean(pts, [d for d in allD if 10 <= d <= B.DSNAP], verbose=False)
+        kept = F.clean(pts, [d for d in allD if 10 <= d <= B.DSNAP_OLD], verbose=False)
```

old 133, new 134:

```diff
-        rows = B.grid(pts, allD, verbose=False, dmaxes=(60.1, B.DSNAP))
+        rows = B.grid(pts, allD, verbose=False, dmaxes=(60.1, B.DSNAP_OLD))
```

## hp/planted_dinf_w67.py (2 hunks)

old 171, new 171:

```diff
-             P.grid_fingerprint(B.load_snapshot(table)[1]) == (P.GRID_N, P.GRID_SHA)),
+             P.grid_fingerprint(B.load_snapshot(table, dsnap=B.DSNAP_OLD)[1]) == (P.GRID_N, P.GRID_SHA)),
```

old 174, new 174:

```diff
-            ("control: the old window's rows are another grid", ne(B.load_snapshot(table)[1])),
+            ("control: the old window's rows are another grid", ne(B.load_snapshot(table, dsnap=B.DSNAP_OLD)[1])),
```

## hp/plot_error_methods.py (1 hunks)

old 73, new 73:

```diff
-     (["Δ∞ = 1.643893746 ± 1.5e-8,", "fit spread, corrected by", "a planted-truth test"], "fits", False)),
+     (["Δ∞ = 1.6438937454 ± 3.0e-9,", "fit spread, corrected by", "a planted-truth test"], "fits", False)),
```

## notes/CLOSED_FORMS.md (1 hunks)

old 22, new 22:

```diff
-| none (free fit) | 1.643893746 ± 0.000000015 | | 0.62 .. 3.4; 1.5×10⁻⁶ | 4.8×10⁻¹³ | |
+| none (free fit) | 1.6438937454 ± 0.0000000030 | | 0.62 .. 3.4; 1.5×10⁻⁶ | 4.8×10⁻¹³ | |
```

## notes/DINF_ANALYTIC.md (2 hunks)

old 239, new 239:

```diff
-$`\Delta = 1.643893746/(\omega/\omega_\infty)`$):
+$`\Delta = 1.6438937454/(\omega/\omega_\infty)`$):
```

old 334, new 334:

```diff
-  is $`1.7\times10^{-5}`$ above the finite-$`D`$ limit of eq. (4), 1.643893746 ± 1.5×10⁻⁸, about 1100 times its bar,
+  is $`1.7\times10^{-5}`$ above the finite-$`D`$ limit of eq. (4), 1.6438937454 ± 3.0×10⁻⁹, about 5800 times its bar,
```

## notes/DINF_WINDOW.md (4 hunks)

old 50, new 50:

```diff
-## README and other lines this would change (proposed, none edited)
+## README and other lines this changed (the headline patch, #1189)
```

old 52, new 52-54:

```diff
-| where | now | proposed |
+Every line changed, with its old and new text, is in `I1189-win2/proposed_headline_lines.md` of the raw-data repository.
+
+| where | before | after |
```

old 59, new 61:

```diff
-| `hp/dinf_budget.py` | `DSNAP = 61.03` | `load_snapshot(dsnap=…)` added, default unchanged; a decision whether the budget moves to 67.767 is the owner's |
+| `hp/dinf_budget.py` | `DSNAP = 61.03` | `DSNAP = 67.767091`, so `python3 dinf_budget.py` prints the quoted number; `--dsnap=61.03` keeps the old window (its range 1.6438937444 to 1.6438937631); `hp/planted_dinf.py` passes `DSNAP_OLD` |
```

old 88, new 90:

```diff
-README line it would change (proposed, not edited): README 866, "A second test with a truth not made by the fitting code
+README line changed: README 866, "A second test with a truth not made by the fitting code
```

## notes/FORMULA_FORMS.md (1 hunks)

old 134-135, new 134-135:

```diff
-times the error (`--mutate`, the control). The series gives Δ∞ = 1.643893745, against the README's 1.643893746 ±
-1.5×10⁻⁸, and Δ(3) = 1.919.
+times the error (`--mutate`, the control). The series gives Δ∞ = 1.643893745, against the README's 1.6438937454 ±
+3.0×10⁻⁹, and Δ(3) = 1.919.
```

## notes/LARGE_D_BASICS.md (2 hunks)

old 325, new 325:

```diff
-  extrapolation's own uncertainty, of the size of Δ∞'s ±1.5×10⁻⁸.
+  extrapolation's own uncertainty, of the size of ±1.5×10⁻⁸ (the spread of the fits on D ≤ 61.03).
```

old 382-384, new 382-385:

```diff
-So the derivation **supports** the assumption behind Δ∞ = 1.643893746 ± 1.5×10⁻⁸: Δ analytic in 1/D up to terms that are
-exponentially small in ω, not in D. That is a conjecture with numerical support, not proved. It predicts no half-integer
-powers and no logs. Since Δ∞ is fitted on D ≤ 61.03 only, none of the large-D chain's issues (§5, §6.3) touch it.
+So the derivation **supports** the assumption behind Δ∞ = 1.6438937454 ± 3.0×10⁻⁹: Δ analytic in 1/D up to terms that
+are exponentially small in ω, not in D. That is a conjecture with numerical support, not proved. It predicts no
+half-integer powers and no logs. Since Δ∞ is fitted on D ≤ 67.77 only, none of the large-D chain's issues (§5, §6.3)
+touch it.
```

## notes/LARGE_D_WALL.md (1 hunks)

old 636, new 636:

```diff
-- **Against D = ∞.** The limit lies inside the fitted Δ∞ = 1.643893746 ± 1.5×10⁻⁸, and inside the inner problem's
+- **Against D = ∞.** The limit lies inside the fitted Δ∞ = 1.6438937454 ± 3.0×10⁻⁹, and inside the inner problem's
```

## notes/LIT_GAPS_DSS.md (1 hunks)

old 327, new 327:

```diff
-| Δ has a minimum near D ≃ 12 | Sorkin–Oren, Sec. V | Δ falls monotonically: 2.4496 (D 11), 2.3892 (12), 2.3374 (13), 2.2924 (14), 1.6829 (263.60); Δ∞ = 1.643893746 ± 1.5×10⁻⁸ | contradicted (`hp/data/delta_all.csv`, README) |
+| Δ has a minimum near D ≃ 12 | Sorkin–Oren, Sec. V | Δ falls monotonically: 2.4496 (D 11), 2.3892 (12), 2.3374 (13), 2.2924 (14), 1.6829 (263.60); Δ∞ = 1.6438937454 ± 3.0×10⁻⁹ | contradicted (`hp/data/delta_all.csv`, README) |
```

## notes/LIT_GAPS_EEG.md (2 hunks)

old 377, new 377:

```diff
-  - Table I's ∞ entry, 1.643911, is 1.73×10⁻⁵ above. That is 1150 times our ±1.5×10⁻⁸, a spread over fit choices,
+  - Table I's ∞ entry, 1.643911, is 1.73×10⁻⁵ above. That is 5750 times our ±3.0×10⁻⁹, a spread over fit choices,
```

old 393, new 393:

```diff
-  - EEG26b's Δ₀ ≈ 1.6439 and Eq. (8) agree with Δ∞ = 1.643893746 ± 1.5×10⁻⁸ in their printed digits.
+  - EEG26b's Δ₀ ≈ 1.6439 and Eq. (8) agree with Δ∞ = 1.6438937454 ± 3.0×10⁻⁹ in their printed digits.
```

## notes/PLANTED_SELECTION.md (2 hunks)

old 826, new 826:

```diff
-- The finite-D value, ω*/ω∞ = 1 (Δ∞ = 1.643893746), lies inside both. The 4×10⁻⁵ gap that section 5.4 reported is gone.
+- The finite-D value, ω*/ω∞ = 1 (Δ∞ = 1.6438937454), lies inside both. The 4×10⁻⁵ gap that section 5.4 reported is gone.
```

old 852, new 852:

```diff
->   Their value, 1.643893746, lies inside it. The range assumes no zeros besides x₀ within |x| ≈ 12. A ring of fifteen
+>   Their value, 1.6438937454, lies inside it. The range assumes no zeros besides x₀ within |x| ≈ 12. A ring of fifteen
```

## notes/SECOND_ORDER.md (3 hunks)

old 165, new 165:

```diff
-N₀ = 2⟨F²⟩ = 7.416425 of the tuned D = ∞ profile (EEG_PROFILE.md §3.5), Δ∞ = 1.643893746 and Δ₁ = 10.37528:
+N₀ = 2⟨F²⟩ = 7.416425 of the tuned D = ∞ profile (EEG_PROFILE.md §3.5), Δ∞ = 1.6438937454 and Δ₁ = 10.37528:
```

old 305, new 305:

```diff
-So the fundamental's amplitude is A(n) = 2.71918 + 14.529/n − 32.84/n² + …. The period is Δ∞ = 1.643893746 (README),
+So the fundamental's amplitude is A(n) = 2.71918 + 14.529/n − 32.84/n² + …. The period is Δ∞ = 1.6438937454 (README),
```

old 532, new 532:

```diff
-| Δ* (n = ∞) | 2.115710 | 1.618638 | 1.645163 | 1.643893746 |
+| Δ* (n = ∞) | 2.115710 | 1.618638 | 1.645163 | 1.6438937454 |
```

## paper/math/main.tex (7 hunks)

old 62, new 62:

```diff
-that depends on the spacetime dimension $D = n + 2$; computed to $D = 61$, it approaches $1.643893746$ as $D \to \infty$, if it is
+that depends on the spacetime dimension $D = n + 2$; computed to $D = 67.77$, it approaches $1.6438937454$ as $D \to \infty$, if it is
```

old 102-103, new 102-103:

```diff
-computed up to $D = 61$, and by full solves to $D = 2\times10^4$, and the echo period approaches a finite limit,
-$\Dinf = 1.643893746$ if $\Delta$ is analytic in $1/D$ (Section~\ref{sec:numbers}).
+computed up to $D = 67.77$, and by full solves to $D = 2\times10^4$, and the echo period approaches a finite limit,
+$\Dinf = 1.6438937454$ if $\Delta$ is analytic in $1/D$ (Section~\ref{sec:numbers}).
```

old 241, new 241:

```diff
-The companion paper~\cite{companion} computes the critical solution at 857 values $8.25 \le D \le 61.03$ in
+The companion paper~\cite{companion} computes the critical solution at 1199 values $8.25 \le D \le 67.77$ in
```

old 243, new 243:

```diff
-$\Dinf = 1.643893746$ and $2\pi/\Dinf = 3.82213590$, to about $10^{-8}$ (an estimator range rather than a calibrated
+$\Dinf = 1.6438937454$ and $2\pi/\Dinf = 3.822135904$, to about $3\times10^{-9}$ (an estimator range rather than a calibrated
```

old 254, new 254:

```diff
-$2\pi/\Dinf$ by $2.4\times10^{-9}$ relative), and the theorem is equally a statement about $\omega$ itself.
+$2\pi/\Dinf$ by $2.8\times10^{-9}$ relative), and the theorem is equally a statement about $\omega$ itself.
```

old 2255, new 2255:

```diff
-from the $D = \infty$ inner equations alone, with no input from the finite-$D$ solutions, against $1.643893746$ from
+from the $D = \infty$ inner equations alone, with no input from the finite-$D$ solutions, against $1.6438937454$ from
```

old 2373, new 2373:

```diff
-$\Delta_\infty = 1.643893746$ and an $r^2$-shift symmetry behind $\gamma_\infty = 1/2$}, in preparation.
+$\Delta_\infty = 1.643893745$ and an $r^2$-shift symmetry behind $\gamma_\infty = 1/2$}, in preparation.
```

## paper/physics/main.tex (13 hunks)

old 21, new 21:

```diff
-evidence for $\Delta_\infty = 1.643893746$ and an $r^2$-shift symmetry behind $\gamma_\infty = 1/2$}
+evidence for $\Delta_\infty = 1.643893745$ and an $r^2$-shift symmetry behind $\gamma_\infty = 1/2$}
```

old 30, new 30:

```diff
-857 points $8.25 \le D \le 61.03$ with a double-double (about 32-digit) solver, and the critical exponent $\gamma$ of the
+1199 points $8.25 \le D \le 67.77$ with a double-double (about 32-digit) solver, and the critical exponent $\gamma$ of the
```

old 34, new 34:

```diff
-prove, analyticity in $1/D$, which gives $\Dinf = 1.643893746 \pm 1.5\times10^{-8}$; an approach to $\Delta = 0$, as
+prove, analyticity in $1/D$, which gives $\Dinf = 1.6438937454 \pm 3.0\times10^{-9}$; an approach to $\Delta = 0$, as
```

old 84, new 84:

```diff
-\item $\Delta(D)$ at 857 points $8.25 \le D \le 61.03$ from a double-double (about 32-digit) solver, $\gamma(D)$ at 67
+\item $\Delta(D)$ at 1199 points $8.25 \le D \le 67.77$ from a double-double (about 32-digit) solver, $\gamma(D)$ at 67
```

old 89, new 89:

```diff
-\item Held-out tests that support analyticity of $\Delta$ in $1/D$, giving $\Dinf = 1.643893746 \pm 1.5\times10^{-8}$; a
+\item Held-out tests that support analyticity of $\Delta$ in $1/D$, giving $\Dinf = 1.6438937454 \pm 3.0\times10^{-9}$; a
```

old 144, new 144:

```diff
-\emph{Double-double solver} ($8.25 \le D \le 61.03$ for the fits, and the values at $D = 4$--$8$ of Table~\ref{tab:values}): double-double arithmetic~\cite{Dekker1971} (about 32 digits) on SIMD vectors;
+\emph{Double-double solver} ($8.25 \le D \le 67.77$ for the fits, and the values at $D = 4$--$8$ of Table~\ref{tab:values}): double-double arithmetic~\cite{Dekker1971} (about 32 digits) on SIMD vectors;
```

old 261, new 261:

```diff
- & & & $\infty$ & $1.643893746 \pm 1.5\times10^{-8}$ & $1/2$ (fits: $\pm5\times10^{-7}$) \\
+ & & & $\infty$ & $1.6438937454 \pm 3.0\times10^{-9}$ & $1/2$ (fits: $\pm5\times10^{-7}$) \\
```

old 360, new 360-361:

```diff
-and cleaning, the limit ranges over $1.643893744$--$1.643893763$, centred on $1.643893754$; fitting on $D \le 45$ alone
+(upper ends $D \le 65.0$ and $D \le 67.77$, on 1199 points) and cleaning, the limit ranges over
+$1.6438937450$--$1.6438937506$, centred on $1.6438937478$; fitting on $D \le 45$ alone
```

old 364-367, new 365-370:

```diff
-term outside the fitted model class. In all six cases the 48 fits put the known limit inside their range, with the
-centre $0.79$--$0.88\times10^{-8}$ above it. A second test, whose planted truth is not made by the fitting code (the
-rational formula of Sec.~\ref{sec:results} carrying the real data's residual pattern), finds $0.78\times10^{-8}$. We
-therefore lower the centre by $0.8\times10^{-8}$ and quote, if $\Delta$ is analytic in $1/D$,
+term outside the fitted model class, with the pass rules written before the first run. In the five graded cases the 48
+fits put the known limit inside their range, with the centre $1.7$--$2.6\times10^{-9}$ above it; two further seeds,
+held out, grade the correction and the bar. A second test, whose planted truth is not made by the fitting code (the
+rational formula of Sec.~\ref{sec:results} with the real data's residual pattern, independent noise per band, and a
+coherent $3\times10^{-15}$ above $D = 60.1$), finds $+3.4\times10^{-9}$, $-1.6\times10^{-10}$ and $+5\times10^{-11}$. We
+therefore lower the centre by $2.4\times10^{-9}$ and quote, if $\Delta$ is analytic in $1/D$,
```

old 369, new 372:

```diff
-\Dinf = 1.643893746 \pm 1.5\times10^{-8}, \qquad \omega_\infty = 2\pi/\Dinf = 3.82213590 \pm 4\times10^{-8},
+\Dinf = 1.6438937454 \pm 3.0\times10^{-9}, \qquad \omega_\infty = 2\pi/\Dinf = 3.822135904 \pm 7\times10^{-9},
```

old 373-375, new 376-381:

```diff
-the planted limit in every graded case of both tests and the 48-fit range except its top $2\times10^{-9}$, which comes from an under-resolved fit. Other
-reasonable rules for choosing the fits, or removing the points the runs themselves flag, widen it to
-$0.7$--$1\times10^{-7}$ (an independent review of the numerics, in the repository). Analyticity is the natural default, since the large-$D$ expansion of the equations has
+the planted limit in every graded case of both tests and the 48-fit range except its top $2.2\times10^{-9}$, which is one
+fit, the lower of the two degrees used, moved by $4.6\times10^{-9}$ by the next. The margin of the second test is thin
+and its offset depends on the noise structure, and the bar is conditional on the points above $D = 60.1$ being good to
+about $3\times10^{-15}$. Other reasonable rules for choosing the fits, or removing the points the runs themselves flag,
+widened the bar of the fits on $D \le 61.03$ to $0.7$--$1\times10^{-7}$ (an independent review of the numerics, in the
+repository); they have not been run on the window to $D = 67.77$. Analyticity is the natural default, since the large-$D$ expansion of the equations has
```

old 433, new 439:

```diff
-none (free fit) & $1.643893746 \pm 1.5\times10^{-8}$ & & $4.8\times10^{-13}$ \\
+none (free fit) & $1.6438937454 \pm 3.0\times10^{-9}$ & & $4.8\times10^{-13}$ \\
```

old 649, new 655:

```diff
-from the $D = \infty$ inner equations alone, against $1.643893746$ from the finite-$D$ solutions, which lies inside
+from the $D = \infty$ inner equations alone, against $1.6438937454$ from the finite-$D$ solutions, which lies inside
```

## reproduce_readme.py (2 hunks)

old 352, new 352:

```diff
-       Q("limits", rx=r"quoted bar\s+\(([\d.]+) to ([\d.]+)\)")])
+       Q("limits", rx=r"of the\s+quoted value\s+\(([\d.]+) to ([\d.]+);")])
```

old 357-371, new 357-360:

```diff
-def planted_dinf_claims(out):
-    """README: the known limit inside the reported range in all six, and a pre-set criterion (the junk) failed in every case."""
-    out = out.split("$ cd ")[-1]  # the last run: a failing first run from the root is followed by one from hp/
-    n_in, n_junk = out.count("inside range True"), out.count("junk caught False")
-    return n_in == 6 and n_junk == 6, f"inside range True in {n_in} of 6, junk caught False in {n_junk} of 6 (README: all six; every case)"
-
-
-row("planted_dinf", "hp/planted_dinf.py", py("hp/planted_dinf.py"), est=3, files=["hp/data/planted_dinf.log"], expect_rc=1,
-    post=planted_dinf_claims, note="README: one of the pre-set criteria failed in every case, so exit 1 is expected",
-    q=[Q("centre", rx=r"centre sits\s+([\d.]+)–([\d.]+)×10⁻⁸ above it", tok=lambda g: [g[0] + "×10⁻⁸", g[1] + "×10⁻⁸"]),
-       # 8e-9: the correction the README applies to the centre of the 48-fit range ("less 0.8×10⁻⁸")
-       Q("largest offset less the correction (derived)", rx=r"differs from that by at most ([\d.]+)×10⁻⁸", tok=lambda g: [g[0] + "×10⁻⁸"],
-         extra=lambda t: [max(Decimal(a) for a in re.findall(r"centre off by ([\d.e+-]+)", t)) - Decimal("8e-9")])])
-row("rv2_planted", "hp/review/rv2_planted.py", py("hp/review/rv2_planted.py"), est=3,
-    q=[Q("offset", rx=r"finds\s+(?:the same offset,\s+)?([\d.]+)×10⁻⁸", tok=lambda g: [g[0] + "×10⁻⁸"])])
+row("planted_dinf_w67", "hp/planted_dinf_w67.py", py("hp/planted_dinf_w67.py", "selftest"), est=1, files=["hp/data/planted_dinf_w67.json"],
+    note="the grid checks and their mutation; the numbers the README quotes from the planted runs (hp/data/planted_dinf_w67.json) are checked by check_numbers.py (dinf_quotes, planted_grid_w67)")
+row("rv2_planted", "hp/review/rv2_planted.py", py("hp/review/rv2_planted.py", "--window=67.767091"), est=3,
+    q=[Q("offsets", rx=r"with the centre ([\d.]+×10⁻⁹), (−[\d.]+×10⁻¹⁰) and \+([\d.]+×10⁻¹¹) above it", tok=lambda g: [g[0], g[1], g[2]])])
```

## solver/delta.svg (3 hunks)

old 6, new 6:

```
- ...8.1 to 5e-06.  Δ∞ = 1.643893746 from the double-double points...
+ ...8.1 to 5e-06.  Δ∞ = 1.6438937454 from the double-double points...
```

old 251, new 251:

```
- ...eight="normal">Δ∞ = 1.643893746  (double-double; formula limi...
+ ...eight="normal">Δ∞ = 1.6438937454  (double-double; formula limi...
```

old 399, new 399:

```
- ...><title>D = ∞: Δ∞ = 1.643893746 ± 1.5e-8 (double-double points, analyt...
+ ...><title>D = ∞: Δ∞ = 1.6438937454 ± 3.0e-9 (double-double points, analyt...
```

## solver/delta_print.svg (2 hunks)

old 176, new 176:

```
- ...eight="normal">Δ∞ = 1.643893746  (double-double; formula limi...
+ ...eight="normal">Δ∞ = 1.6438937454  (double-double; formula limi...
```

old 317, new 317:

```
- ...><title>D = ∞: Δ∞ = 1.643893746 ± 1.5e-8 (double-double points, analyt...
+ ...><title>D = ∞: Δ∞ = 1.6438937454 ± 3.0e-9 (double-double points, analyt...
```

## solver/extrapolation.svg (2 hunks)

old 7, new 7:

```
- ...one left, with Δ∞ = 1.643893746; the faded curves are ruled o...
+ ...one left, with Δ∞ = 1.6438937454; the faded curves are ruled o...
```

old 67, new 67:

```
- ...∞ (double-double) = 1.643893746</text>...
+ ...∞ (double-double) = 1.6438937454</text>...
```

## solver/inner_pert/nnlo_closed_form.py (1 hunks)

old 41, new 41:

```diff
-DELTA_SERIES = (1.643893746, 10.3753, -49.1685)    # Delta_inf (README), Delta_1, Delta_2 (FIRST_ORDER.md 6, SECOND_ORDER.md)
+DELTA_SERIES = (1.6438937454, 10.3753, -49.1685)    # Delta_inf (README), Delta_1, Delta_2 (FIRST_ORDER.md 6, SECOND_ORDER.md)
```

## solver/inner_pert/second_order_eeg.py (2 hunks)

old 296, new 296:

```diff
-    # data/tuned_profile_A2.71918.txt), Delta_0 = 1.643893746 (README), Delta_1 = 10.37528 (first_order_fits.py)
+    # data/tuned_profile_A2.71918.txt), Delta_0 = 1.6438937454 (README), Delta_1 = 10.37528 (first_order_fits.py)
```

old 302, new 302:

```diff
-    D0v, D1v = 1.643893746, 10.37528
+    D0v, D1v = 1.6438937454, 10.37528
```

## solver/inner_pert/second_order_fits.py (5 hunks)

old 16, new 16:

```diff
-      Delta_inf within 1.5e-8 (the README's bar), and the spread of those Delta_inf is not larger than the spread of
+      Delta_inf within BAR = 3.0e-9 (the README's bar), and the spread of those Delta_inf is not larger than the spread of
```

old 19, new 19:

```diff
-      fit misses the residual criterion (max|res| > 1e-13) or moves Delta_inf by more than 1.5e-8.
+      fit misses the residual criterion (max|res| > 1e-13) or moves Delta_inf by more than BAR.
```

old 52-51, new 53:

```diff
+BAR = 3.0e-9          # the README's bar of Delta_inf (hp/data/planted_dinf_w67.json)
```

old 175-176, new 176-177:

```diff
-            flag = "ok" if abs(err) <= 1.5e-8 else "MISS"
-            p2 &= abs(err) <= 1.5e-8
+            flag = "ok" if abs(err) <= BAR else "MISS"
+            p2 &= abs(err) <= BAR
```

old 186, new 187:

```diff
-    fired = all(r["res"] > RES or abs(r["D0"] - D0t) > 1.5e-8 for r in fx3)
+    fired = all(r["res"] > RES or abs(r["D0"] - D0t) > BAR for r in fx3)
```

## solver/inner_pert/second_order_table.py (1 hunks)

old 67, new 67:

```diff
-Dinf = 1.643893746
+Dinf = 1.6438937454
```

## solver/lit_gaps/eeg_consistency.py (2 hunks)

old 5, new 5:

```diff
-  Ours:   Delta_inf 1.643893746 +- 1.5e-8 (README), Delta_1 10.3753 (notes/FIRST_ORDER.md, fit row), the tuned D = inf
+  Ours:   Delta_inf 1.6438937454 +- 3.0e-9 (README), Delta_1 10.3753 (notes/FIRST_ORDER.md, fit row), the tuned D = inf
```

old 19, new 19:

```diff
-dinf_ours, dinf_err = 1.643893746, 1.5e-8
+dinf_ours, dinf_err = 1.6438937454, 3.0e-9
```

## solver/lit_gaps/nlo_condition_check.py (2 hunks)

old 12, new 12:

```diff
-           Delta = 1.643893746.
+           Delta = 1.6438937454.
```

old 61, new 61:

```diff
-    zeros_R(tuned, mp.mpf('1.643893746'), "tuned D = inf profile F (SECOND_ORDER 1.2)")
+    zeros_R(tuned, mp.mpf('1.6438937454'), "tuned D = inf profile F (SECOND_ORDER 1.2)")
```

## solver/physics.svg (1 hunks)

old 41, new 41:

```
- ...= infinity: Delta = 1.643893746, e^Delta = 5.175</title></g>...
+ ...= infinity: Delta = 1.6438937454, e^Delta = 5.175</title></g>...
```

## solver/plot_delta.py (4 hunks)

old 58-59, new 58-59:

```diff
-# 10 <= D <= 60), if Delta is analytic in 1/D; README.
-DINF_DD = 1.643893746  # the quoted value: centre of the 48-fit range less the planted-truth bias (README)
+# 10 <= D <= 67.77), if Delta is analytic in 1/D; README.
+DINF_DD = 1.6438937454  # the quoted value: centre of the 48-fit range less the planted-truth offset (README)
```

old 387, new 387:

```diff
-                         + f".  Δ∞ = {DINF_DD:.9f} from the double-double points, γ∞ = 1/2", size=12)
+                         + f".  Δ∞ = {DINF_DD:.10f} from the double-double points, γ∞ = 1/2", size=12)
```

old 455, new 455:

```diff
-    svg.text(xa, A.sy(DINF_DD) + 16, f"Δ∞ = {DINF_DD:.9f}  (double-double; formula limit {dinf:.6f})",
+    svg.text(xa, A.sy(DINF_DD) + 16, f"Δ∞ = {DINF_DD:.10f}  (double-double; formula limit {dinf:.6f})",
```

old 480, new 480:

```diff
-    marker(svg, B.sx(0), B.sy(DINF_DD), SERIES[1], f"D = ∞: Δ∞ = {DINF_DD:.9f} ± 1.5e-8 (double-double points, analytic "
+    marker(svg, B.sx(0), B.sy(DINF_DD), SERIES[1], f"D = ∞: Δ∞ = {DINF_DD:.10f} ± 3.0e-9 (double-double points, analytic "
```

## solver/plot_extrapolation.py (2 hunks)

old 95, new 95:

```diff
-    svg.text(16, 84, f"The analytic family (blue) is the one left, with Δ∞ = {DINF_DD:.9f}; the faded curves are ruled out.",
+    svg.text(16, 84, f"The analytic family (blue) is the one left, with Δ∞ = {DINF_DD:.10f}; the faded curves are ruled out.",
```

old 128, new 128:

```diff
-        svg.text(px + pw + 6, yl, f"{name} = {v:.9f}" if name.startswith("Δ∞") else f"{name} = {v:.4f}", size=10,
+        svg.text(px + pw + 6, yl, f"{name} = {v:.10f}" if name.startswith("Δ∞") else f"{name} = {v:.4f}", size=10,
```

## solver/plot_physics.py (1 hunks)

old 35, new 35:

```diff
-DINF = 1.643893746
+DINF = 1.6438937454
```
