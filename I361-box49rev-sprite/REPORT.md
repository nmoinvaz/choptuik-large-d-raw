# Report: independent review of section 15 of the second box program (#361, P2), 2026-12-25 04:29 to 05:30 UTC

## Verdict

**The claim stands for every real D >= 240.1** (every real e in [0, 21/5000]; 2 + 5000/21 = 240.095). No interval fails, so
there is no D below which it stops. I found no wrong bound. Two gaps in the argument (conditions the program does not test, both true
at all 49 records) and six wordings. The review is `proof/A_all_box_49_review.md` (144 lines). Status of the claim stays *certified*
(trusted code of section 11); my checks are a second implementation of the assembly and samples, *numerical evidence*, not a proof.

## Branch `wip/i361-box49-review` (from fc9f035c8), raw commit

```
0c610bb79 proof: review of section 15 of the second box certificate (D >= 240.1)
3619bce34 nk_box_49_z2.py: central differences of D Phi against Z2 over a†
db8524a52 nk_box_49_ratios.py, _lemma1.py: sample ratios and the disc step
fde367d03 nk_box_49_check.py: print the part maxima and the joins between centers
f87d1128e nk_box_49_diff.py: the two program versions agree at nonzero width
b41b9df5a nk_box_49_check.py: assemble the 49 records from records and centers
```

Patches: `~/out361box49rev/patches/`. Raw output: commit 114d3474 in the sprite's clone `~/raw361box49` (sparse, folder
`I361-box49rev-sprite/`, patch in `~/out361box49rev/rawpatch/`). I could not push. INDEX.md is NOT regenerated there (a sparse clone makes
a wrong one): run `python3 make_index.py` on a full clone after applying the patch.

## Commands, exit codes and decisive lines (all logs in the raw folder; `logs/summary.txt` is `final.sh`'s)

| command | rc | decisive line |
|---|---|---|
| `nk_box_49_diff.py OLD NEW` | 0 | EQUAL: NEW with its zero-width branches taken out is OLD, as a syntax tree |
| the same, `--mutate=const`, `--mutate=guard` | 1, 1 | differs near `1e-12`; not the 2 + 1 + 1 replacements |
| `nk_box_49_check.sh RAW --csv=… --table` | 0 | 49 records, 48 joins, last end 21/5000; largest Z 0.966707; margin 1.696 on the last interval; disc ≥ 10.00 half-widths |
| the same with `--mutate=zraise,drop,moved,endpoint,dropterm,kdeg,disc` | 1 each | see section 7 of the review (each fault names its own failed check) |
| `nk_box_low_check.py sample` ×4 (e = 3.8386e-3, 4.0703e-3, 4.0547e-3, 4.1942e-3) | OK printed (nohup: code not kept; the script returns 0 on OK) | largest ratio 0.866, 0.853, 0.852, 0.867, all at (67, 1) |
| the same on the last interval with `--mutate=noinv` | FAILS printed | largest ratio 7.04 |
| `nk_box_49_ratios.py s1…s4` / `s4_noinv` | 0 / 1 | OK / FAILS |
| `nk_box_49_disc.py` (two r = 10 intervals) / `--mutate=shrink` | 0 / 1 | Σ\|dΦ h\| ≤ 0.0192 M_h, 0.0617 M_ω at t = ±10 |
| `nk_box_49_lemma1.py` last interval, rdisc 1/8000, 1/7000, 1/6800, 1/6600, 1/6400 | 0 | closes (e_r 0.004315 to 0.004346) |
| the same at 1/6000, 1/5600, 1/5200, 1/4800 | 1 | Lemma 1 does not close at level 67 (e_r from 0.004357) |
| `nk_box_49_z2.py` last interval, 36 pairs | OK printed | largest ‖D²Φ[k, h]‖ ≥ 3.641 of Z2/a† = 1763 (2.1×10⁻³) |
| `nk_box_49_z2.py --quick --mutate=bound` | FAILS printed (nohup: code not kept; the script returns 1 on FAILS) | 3.641 above 0.0018 |
| `nk_box_49_repeat.py` macm3 against dh610 / `--mutate=shift` | 0 / 1 | the others move ≤ 1.01× the 5.18×10⁻¹¹ change of ‖A‖; Z by 4.9×10⁻¹⁴ |
| `nk_box_second_delta.py --parts=…` / `--mutate=shift` | 0 / 1 | 216 of 216 / 0 of 216 stored rows inside |
| `wrap_prose.py --since`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check` (after `write`), `check_csv_makers.py`, `check_la_sites.py` | 0 each | 2209 links, 0 broken; check: pass |

## What is not done

- Lemma 1 and Lemma 3 on the complex disc are not recomputed independently (my fixed-point code takes a real rational e). I computed the
  columns at the real diameter t = ±10 of the two r = 10 discs only: 0.019 and 0.062 of M. M's value on complex t rests on the program.
- No interval was run again (10.5 GB; the sprite has 8). The repeat on dh610 was compared, not made.
- Z2 only against a lower bound at the centre (central differences), not on the ball of radius r*.
- No full Lemma-1 closing margin for the other 16 intervals (only the last: 0.7% to 1.0% in e_r).
- The records of section 12 and 14 (32 intervals) were reassembled (Z, Y0, radii, joins) but not re-sampled; they were reviewed before.

## Anything wrong in the notes (section 15 of `proof/A_all_box_second.md`, unless named)

1. l. 681: "Z … rises with e, to 0.9663 at e = 21/5000": the largest Z is 0.9667 on [81/20000, 41/10000]; Z drops to 0.9568 at 41/10000
   (disc 10 half-widths, interpolation part 0.0129, against 8×10⁻⁴ one step on) and rises again.
2. l. 682: "the range ends for lack of run time": the margin (1 − Z)²/(2Z₂Y₀) of the last five intervals is 3.02, 2.65, 2.30, 1.98, 1.70; a quadratic
   fit of its log crosses 1 near e = 0.00426 (a fit, not a run). Lemma 1 on the disc limits e_r near 0.0043 as well.
3. l. 695: "out of reach by any choice of J": J = 60, 66, 72 were run.
4. l. 624, 671 to 673: 2 + 5000/21 = 240.095, printed 240.10 (rounded inward, fine as a claim of D ≥ 240.10, wrong as an equality);
   D labels 279.77, 245.90, 245.91 are rounded inward, and leave slivers between the rows although the e ranges touch exactly.
5. l. 711: "differ from the 9th digit on": r_min differs at the 11th digit, Z at the 13th (the change of ‖A‖ is 5.2×10⁻¹¹).
6. l. 10, `proof/A_finite_D.md` l. 44, `notes/ALL_HARMONICS_MAP.md` l. 32: "not reviewed".
7. Program (not changed by me): l. 662 never tests r = rdisc/h > 1 (τ would turn negative, Z too small, silently); l. 928 to 944 does
   not test x < ω̲ − r\* and swallows `SystemExit`. Both hold at the 49 records. A change gives the program a new hash; the guards
   cannot change a number at these settings (they only add a `SystemExit`), so the records stay valid, but the table's `EARLIER` list
   would need the new hash if records are made again.

Proposed diffs (not applied):

```diff
--- a/solver/inner_conv/nk_box_second.py
+++ b/solver/inner_conv/nk_box_second.py
@@ bounds, after l. 662
+        if s.h and not r > 1: raise SystemExit("the disc must hold more than the interval")
@@ second, def g(x), first line
+            if not x < wl: raise SystemExit("the Cauchy radius is not below omega")
--- a/proof/A_all_box_second.md
+++ b/proof/A_all_box_second.md
-Section 15 carries it on to e = 21/5000 (D = 240.1) and is not reviewed.
+Section 15 carries it on to e = 21/5000 (D = 240.095) and was reviewed once: [A_all_box_49_review.md](A_all_box_49_review.md).
-every real e in [0, 21/5000], so every D from 2 + 5000/21 = 240.10 up. e = 1/198 (D = 200) is not reached.
+every real e in [0, 21/5000], so every D from 2 + 5000/21 = 240.095 up. e = 1/198 (D = 200) is not reached.
-**Where it stops.** Z at the near column (67, 1) rises with e, to 0.9663 at e = 21/5000, and (1 − Z)² = 1.1×10⁻³ there
-against 2Z₂Y₀ = 6.7×10⁻⁴. So every interval closes, and the range ends for lack of run time. Two limits lie ahead, and
+**Where it stops.** Z at the near column (67, 1) is 0.9667 at most, on [81/20000, 41/10000], and 0.9663 on the last interval,
+where (1 − Z)² = 1.1×10⁻³ against 2Z₂Y₀ = 6.7×10⁻⁴; the margin fell from 3.0 to 1.7 over the last five. Two limits lie ahead, and
-- e = 1/198 = 0.00505 is out of reach by any choice of J, on these trends. Lemma 1 already fails at e_r = 0.0046 with J
+- e = 1/198 = 0.00505 is out of reach for J = 60, 66 and 72, and on these trends for others. Lemma 1 already fails at e_r = 0.0046 with J
-1.31580069×10⁻¹², as on the first machine. The bounds differ from the 9th digit on, as the note on machines in AGENTS.md
+1.31580069×10⁻¹², as on the first machine. The bounds differ by at most 6.2×10⁻¹¹ relative, as the note on machines in AGENTS.md
```

(After this review the "not reviewed" sentences of A_finite_D.md l. 44 and ALL_HARMONICS_MAP.md l. 32 can say "reviewed once,
proof/A_all_box_49_review.md".)

## Proposed findings row (text 323 characters; status certified)

F991, 2026-12-25, "F990 reviewed with scripts that import none of its program: Z, Y0, radii, end points and the 48 joins of the 49 records rebuilt
in ball arithmetic; four values of e with 20 columns each (ratio at most 0.867), a second-derivative sample and a repeat on dh610 agree. No
wrong bound; two untested conditions hold at every record.", certified, result, Krawczyk certificates, #361, raw I361-box49rev-sprite 114d3474.

## Proposed issue comment (#361)

Section 15 of the second box program (17 intervals, e in [9/2500, 21/5000], D ≥ 240.1) was reviewed once with scripts that share none of the
program's code (branch wip/i361-box49-review, proof/A_all_box_49_review.md). **The claim stands.** No wrong bound. The two program versions
differ only in four guarded lines (a syntax-tree comparison is equal at positive width). From the 49 records and the centers I rebuilt Z, Y₀, the
discriminant, r_min and r_max in ball arithmetic, the end points as exact fractions (touching) and all 48 joins: the least margin
(1 − Z)²/(2Z₂Y₀) is 1.696 on [209/50000, 21/5000]; the joins differ by ≤ 2.5×10⁻²⁵ at 9/2500, 1/250, 41/10000. At four values of e (none a node) my
residual is ≤ 1.0×10⁻¹⁸ against Y₀ ≥ 1.1×10⁻¹⁴ and the 20 columns are below the records' bounds, the largest ratio 0.867 at (67, 1). The repeat on
dh610 differs from the first record by ≤ 6.2×10⁻¹¹ relative, which is the 5.2×10⁻¹¹ change of ‖A‖. Two conditions the program does not test (the disc
holds more than the interval, r > 1; the Cauchy radius of Lemma 9 is below ω̲) hold at all 49 records. Six wordings in section 15, with diffs, in
the review. Not done: Lemmas 1 and 3 on complex e (checked on the real diameter only) and a full rerun of an interval.
