# REPORT: independent review of J1_close_M3 (Lemma J1 at three harmonics, #364)

Worktree `~/w364y`, branch `wip/i364-j1close3-review` (base 89257bc46). Started 2026-12-23 21:14 UTC (`start.txt`). Written for t5.

## Verdict

**Holds with corrections.** No gap in Lemma C′, in the stage induction for (M), or in the Schwarz step as arguments. My own
closing (code of my own, none imported from `j1_close_M3.py`) reproduces the program's ρ in all 9 rows (u\* = 0.0045, 0.0072,
0.00855; ln n = 82, 89, 100) and the ln n = 73 rows to 4×10⁻¹⁴ (ρ = 0.945485 at u\* = 0.00855, pad 10⁻¹⁰, L₀ = 20 J-arc).
Findings (`proof/J1_close_M3_review.md` §7): **E1** (error of statement): the lemma says 0 < u\* ≤ 0.00855, the closing runs three
values. **S1 to S3** (should fix): the Schwarz polydisc sup of the quotient blocks below z = 2×10⁻⁵; ln n = 73 has 5 % slack and a
3 % dependence on a numerical-evidence J-arc record; (M) needs steps 2 to 4 of B1_ustar_M §3 because the stiff exponent alone is
108 > 73 (no route test at M = 3). **N1 to N6**: notes. G_max: my independent enclosures on the ten worst cells are 57.47 to 58.22
(stored 55.6 to 57.28), ρ(73) = 0.962 with them; a sampled lower bound is 20.25.

## The branch's commits

```
6398dd1c proof: review of J1_close_M3, Lemma J1 at three harmonics (#364)       proof/J1_close_M3_review.md (110 lines), SOFTWARE.md's folder list
69cf689c check_la_sites: exempt the libm values of j1_close_M3_rev.py
f2651d1c j1_close_M3_rev.py: independent checks of the J1(3) closing
```
Patches: `~/out364y/patches/` (`git format-patch 89257bc46..HEAD`). Raw output: `~/out364y/raw/I364-j1close3-rev-sprite/` (README first; t5 copies it to the raw-data repository).
Edited files: those three paths and `solver/proof/check_la_sites.py`; nothing else.

## Commands (exit code, decisive line; logs in `~/out364y/final/`, copied to `raw/I364-j1close3-rev-sprite/`)

`~/out364y/run_all.sh` runs all of them (about 8 min, one process, `nice -n 10`); the table is `final/exits.txt`.

| command (`j1_close_M3_rev.py ...`) | exit | decisive line |
|---|---|---|
| `counts`; `counts --mutate=m1` | 0; 1 | NO = M + 1, NE = M + 2, NY = 3M + 4 = 13; M = 1's counts: caught |
| `schwarz`; `--mutate=no2` | 0; 1 | Möbius maps: 0.696 of the bound 2Mω/r; without the 2: 1.393 |
| `holo`; `--mutate=noi` | 0; 1 | D_r − e^{iθ}f_Y D = 0 symbolically; without the i it is not |
| `close` (9 rows, pad 10⁻¹²); `--mutate=count1`, `slow`, `slow6` | 0; 1, 1, 1 | largest relative difference to the program's ρ 4.15×10⁻¹⁴; the mutations differ by 0.5, 94, 9×10⁴ |
| `close` at ln n = 73 (L₀ = 73 records, pad 10⁻¹⁰); `--mutate=count1` | 0; 1 | 2.7×10⁻¹⁴; ρ(0.00855) = 0.945485 |
| `chain` ln n = 82, 73; `--mutate=self`; `--mutate=improve1` | 0, 0; 1; 1 | order A < Fp < Re_1 < S_1 < Re_2 ...; a circle; ball = bound |
| `domain` (73); `--mutate=rp` (r_p = 0.105) | 0; 1 | max U₀ρ/(cos + sin) 0.9479 = stored; 1.040 |
| `margins` ln n = 82, 73 | 0, 0 | factors on ℓ_F: 6.15, 1.05; table in the note §6 |
| `seg` ratio 1.002, 1.0003; `extrap` | 0, 0; 0 | mine above stored gF, gC by 0.1 %; limits 62.7210, 161.431 (stored 62.7243, 161.452 at cells ≥ 1) |
| `pts` | 0 | z = 10⁻⁵: gF 63.6; 10⁻⁶: 80.6; 10⁻⁸: 2093 (the polydisc's Ct-widening/z) |
| `G` (random phases and ascent); `--mutate=stored4` | 0; 1 | found/stored = 0.350; with the stored value ÷ 4: caught |
| `Gball` K = 24 | 0 | 96.80 at [0.00773, 0.00855] (naive); K = 192, ratio 1.005: 70.67 |
| `Gball` K = 96, `--splitP=2`, the ten worst cells | 0 each | 57.47 (cell 51) to 58.22 (cell 60), stored 55.62 to 57.28 |
| `Gz` (7 complex cells of R_5) | 0 | finite everywhere, naive G enclosure 108 to 374 |
| `wpad` L₀ = 73, Z = 0.0027; L₀ = 82, Z = 0.0020935 | 0, 0 | θ = 1 − 1.132×10⁻⁶ and 1 − 1.209×10⁻⁵ at the program's pad and at XBALL τ₀ (to 2×10⁻⁹) |
| `break` (the program's `close` on records with one input changed) | 0 | 8 of 8 exit 0: ℓ_P,ℓ_C,ℓ_ϑ × 10⁹, vt_lip × 10⁹, Linv × 10⁹, ‖Ξ‖ × 10³, P_sup × 10⁹, K_P × 30, g_C × 30 |

Lints (from the root unless noted): `wrap_prose.py --since 89257bc46` 0; `proof_status_lint.py` 0; `check_links.py` 0;
`make_doc_index.py check` 0 (after `write`, which changed SOFTWARE.md's folder list); `check_la_sites.py` (solver/proof) 0
(seven libm sites of my script exempted in `check_la_sites.py`, one `** 2` rewritten); `check_csv_makers.py` 0 (no CSV added).

## Forecast and score

`~/out364y/forecast.md`: every exit code as forecast; the Gball K = 96, splitP = 2 run was forecast late (see there).

## What is not done

- A route test at M = 3 (only spirals can be compared; the real route amplifies the fast mode by e^{108}).
- A second implementation of H2's chains and of B5(1)(3)'s sups and x (I reuse `b5_bounds` for `wpad`).
- u\* between the three; (S1)'s n₁, (N) by hand.
- A numerical check of lemma S, ε_L and the flows (reviewed in J1_flow_M3_review).

## Anything wrong in the notes

- J1_close_M3 §4 (E1): "0 < u\* ≤ 0.00855" against three u\*.
- J1_close_M3 §1 (d): "x_max ≤ 6.1×10⁵": the value at Z = 0.0027 is 6.143×10⁵ (`start.json`).
- J1_close_M3 §3: "J1_flow_M3's sampled g, κ agree within 7 %": the sampled g_P = 101.2 is *above* the enclosed 98.50 (mine 98.50).
- J1_close_M3 §1 (d) quotes θ = 1 − 1.2×10⁻⁵ at Z₀ only; the anchor of the chains, Z = 0.0027, has 1 − 1.1×10⁻⁶ (still strict).
- J1_close_M3's verdict says *certified*; H2's chains have one implementation, a second is pending (`wip/i364-h2second`).

## Proposed findings row (status word: *certified*, *conditional*)

Lemma J1(3): ρ < 1 at u\* = 0.0045, 0.0072, 0.00855 for ln n ≥ 82 (0.151 at 0.00855), 0.945 at ln n = 73; closing re-derived and recomputed independently (4×10⁻¹⁴); *conditional* on lemma S(3), B8(3) arc mode, H2's chains (one implementation), (N) and (S1) by hand, Braaksma; u\* between the three not shown.

## Proposed issue comment

Review of J1_close_M3 (branch `wip/i364-j1close3-review`, `proof/J1_close_M3_review.md`): holds with corrections. Lemma C′ (flow along rays, D ≡ 0, sublevel sets, finiteness before the improvement) and the stage induction for (M) have no gap; my own closing reproduces all rows to 4×10⁻¹⁴. Correct: (E1) the lemma's u\* range (three values run); the Schwarz sup of the quotient blocks below 2×10⁻⁵ (no number moves); say that ln n = 73 has 5 % slack. Open: (M) at M = 3 needs continuity in n (stiff exponent 108 > 73), (N) and (S1) by hand; G_max has no independent upper bound; H2's second implementation pending.
