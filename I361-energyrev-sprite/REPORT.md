# Report: independent review of the energy estimate (#361, P13)

Branch `wip/i361-energy-review` (worktree `~/wenergyrev`, from 211dd0f78). Started 2026-12-26 05:30 UTC.

## Verdict

**The claim stands.** Every step I could test reproduces: the level-k rate β_k = (n+1)/2 − (k+1) + (k+½)m_x is an
exact identity at top order for k = 1, 2 and n = 5, 6, 20 (exact rationals, 50 states each, constraint terms in), the
level equations have no singular term (sympy, n symbolic, k ≤ 3), and m_x ≤ 0.1075 follows from m = 1.5376 by my own
route (0.10714, a sharper bound). Nothing is a wrong step that changes the conclusion. Ranked findings, each in
proof/A_all_modes_energy_review.md:

1. *wrong step in the justification, the bound is valid:* §4's formula P_l(If) = ∫s^{1+l}(P_lf)(sx)ds is false for
   I f = e∫y f. With d(If) = e x f the top-order non-local coefficients are c e x Ψ_b and (−1)^k c e x Π_b: no J term,
   no k a′ term. The note's a₁, a₂ overcount. C_nl 0.92 → 0.37 at D = 1113.11, k1 624 → 623.
2. *gap:* §5's induction on levels i is not closed for i ≤ (n−3)/2 (the non-local terms need Lemma P with j >
   (n−3)/2). Repair: Gronwall on ‖·‖_(k−1) and on |W|_k with Lemma P at j = k−1.
3. *gap:* Nussbaum's formula is for the ball measure and the proof uses diameters (equivalent up to 2); the essential
   spectrum Lemma B needs should be quoted. I read only secondary descriptions (Nussbaum 1970, Hennion 1993 not read).
4. *gap:* Theorem E for D in [1114, 2002) uses Theorem A of smooth, stated for D ≥ 2002. Its inputs hold in box 2.
5. *wording:* "I is bounded only above (n−3)/2" (only level 0 of g = I hE is the obstruction); "within 0.2" (mine:
   0.12 to 0.18 and 0.30 to 0.38); smooth §2 "R = 2.17" is 3.07.

Part 2 (O1 to O4) is written as a separate section of the review, marked mine and not reviewed. I did it because no
finding changes the conclusion.

## Commits

```
cac98900a mode_energy_review: principal identity with n and X symbolic
240044c4c proof: review of the energy estimate; folder list
e1fc92f1b proof: review of the energy estimate for smooth modes (#361)
654deba89 mode_energy_review: the g check tests that no P_i g with i >= 1 appears
8197bc41f mode_energy_review: controls, smooth bumps, Hardy checks; first draft of the review
7e855f3a7 mode_energy_review: fix the total-slack sign, debug line
d4419f191 mode_energy_review: levels, constants, controls
8833afaf8 mode_energy_review: independent checks of the energy estimate (wip)
```
Patches: `~/outenergyrev/patches/`. Files added: `proof/A_all_modes_energy_review.md` (179 lines), `solver/inner_conv/mode_energy_review.py`;
`make_doc_index.py write` changed one count in `SOFTWARE.md`.

## Commands (all from `solver/inner_conv`, under `nice -n 10`, `ulimit -v 3500000`)

| command | exit | decisive line |
|---|---|---|
| `mode_energy_review.py system` | 0 | 5 ok: linearized Y, Z, E equations = the note's (Π, Ψ) system with hc, S₁, R₁; residuals 0 |
| `speeds` | 0 | X − sup\|c\| ≥ 0.0624 (box 1), 0.0641 (box 2) |
| `level --kmax=3` | 0 | 15 ok: top non-local coefficient c e x Ψ_b, (−1)^k c e x Π_b; g enters only as P₀g |
| `hlevels` | 0 | P_kHf = H_kP_kf; ratio to q_k ≤ 0.76; ‖If_ε‖/‖f_ε‖ = 1.26, 16.3, 166.8; the note's I identity false |
| `lemmap` | 0 | Lemma P V-type ratio 1.0000, S-type 0.53; Hardy S-type 0.50; identity defect 0 |
| `energy --n=5,6,20 --k=1,2 --states=50` | 0 | 30 ok, 0 FAIL: principal slack ≥ 0.117, N_top slack ≥ 0.008, total slack ≥ 0.29 (log `energy2.log`, 12 min) |
| `number` | 0 | 12 ok: own m_x 0.10714 at D = 10018/9 (note 0.10750); k1 623 (note 624) |
| `controls` | 0 | 11 mutants (before `principal`) each exit 1, in `all.log` |
| `all` (06:40 to 06:55, before `principal` was added) | 0 | 87 checks ok incl. 11 controls, each mutant exit 1; `all.log` ends `ALL EXIT 0` |
| `principal` (n and X symbolic, k = 0 to 3), `principal --mutate=noflux` | 0, 1 | difference 0 for k = 0..3; the mutant exits 1 |
| `conv.py zero first 46 0.05 3,7,13,17 --out=inf17.npz` | 0 | 3.5 min CPU; radius 0.0772 |
| `conv.py go inf17.npz 17:46:0.05:D --out=st`, D = 1114, 1500, 1999 | 0 | \|R\| 2e-15, 5e-16; 67 s, 7 s, 4 s |
| `mode_smooth_check.py disc` (3 states) | 0 | 9 ok: e sup\|c\|²/r ≤ 0.25, min flux ≥ 0.50, contraction ≤ 0.72 |
| `mode_smooth_check.py cone` (3 states) | 0 | 18 ok: slope 0.4409, 0.4406, 0.4404; k0 = 559, 752, 1002 |
| `mode_smooth_check.py transport` (D = 1114) | 0 | residual 7.2×10⁻⁹ against terms of 25 |
| `wrap_prose.py --since 211dd0f78`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_la_sites.py`, `check_csv_makers.py` | 0 each | `wrap_prose` 0, `proof_status_lint` 0, `check_links` 0, `make_doc_index check` 0 (after `write`), `check_la_sites` 0, `check_csv_makers` 0; no CSV added |

## Not done

- Nussbaum 1970 and Hennion 1993 are not read, only descriptions of them (WebSearch; the PDFs would not convert).
- `all` was run once, before `principal` was added; `principal` and its mutant were run alone. The 12th control
  (`principal --mutate=noflux`) is in `controls` but its exit was checked by hand.
- The sup norms in `energy` (the constants q_k, a, b, sup|R₁|, m_x of the planted background) are float grid maxima
  times 1.001, not enclosures. The identities and the slack of the rates are exact rationals.
- Section 3 of the note is checked for k = 1, 2 only (k = 3 symbolically). A check of the compactness of the
  non-local top term (a(x) = c e x Ψ_b vanishes like x² at 0 and H_k smooths away from 0, so it would not enter the
  essential radius at all) is a sketch (review §4, last item), not checked further.
- The new states (D = 1114, 1500, 1999) are float64 and stored in `~/outenergyrev/states`, not in the raw-data
  repository: scratch for one `disc`/`cone`/`transport` run. Nothing in the review file depends on a stored file.
- No GitHub access: nothing pushed or posted.

## Anything wrong in the notes

- A_all_modes_energy.md §4: the formula for P_l(I f) (finding 1) and the constants a₁, a₂.
- A_all_modes_energy.md §3: "within 0.2" holds for k = 1 only (mine: 0.12 to 0.18 for k = 1, 0.30 to 0.38 for k = 2).
- A_all_modes_smooth.md §2: "For r = 4em² (D = 2002) R = 2.17 > X": R = √(r/e) = 2m = 3.07; 2.17 is r = 2em².
- A_all_modes_smooth.md Theorem A and Theorem S are stated for D ≥ 2002; the inputs hold for D ≥ 10018/9.
- A_finite_D.md §6 says "no independent review yet" for `cone_range.py`; findings F1037 records one.
- data/mode_energy.csv: C_nl at D = 1114 (0.995) is above the value at 1113.11 (0.92): the nodes' constant depends on
  the integer k0 = ⌈(n+5)/2⌉ through J. A symptom of finding 1, gone with the exact coefficient.

## Proposed findings row

Status word: *conditional* (on the repairs of findings 2 to 4 and on Part 2, which nobody has reviewed).

> Second-program review of the energy estimate behind (HF), D >= 1114: the level-k rate and its 2k+1 coupling hold exactly (k = 1, 2, n = 5, 6, 20, constraint terms in); m_x <= 0.1075 reproduces. The non-local top term is c e x Psi_b (k1 624 to 623); the level induction needs Lemma P at j = k-1; smooth's Theorem A is needed from D = 10018/9. Claim stands.

## Proposed issue comment

Review of the energy estimate (A_all_modes_energy.md) is in `proof/A_all_modes_energy_review.md` on branch `wip/i361-energy-review`.

The claim stands. The level-k rate (n+1)/2 − (k+1) + (k+½)m_x is exact at top order (exact rationals, k = 1, 2, n = 5, 6, 20, constraint terms in, 50 states each; sympy with n symbolic for k ≤ 3), and m_x ≤ 0.1075 follows from m = 1.5376 by a second route (0.10714).

| finding | rank | effect |
|---|---|---|
| P_l(I f) formula of §4 is false; top-order coefficients are c e x Ψ_b and (−1)^k c e x Π_b | wrong justification, bound valid | C_nl 0.92 → 0.37, k1 624 → 623 |
| §5 induction on levels is not closed for i ≤ (n−3)/2 | gap | Gronwall on ‖·‖_(k−1) and on the top level, Lemma P at j = k−1 |
| Nussbaum's formula is for the ball measure; quote the essential spectrum Lemma B needs | gap | wording of a citation |
| Theorem A of smooth is stated for D ≥ 2002 | gap | its inputs hold in box 2; `disc`, `cone`, `transport` pass on new states at D = 1114, 1500, 1999 |

Part 2 of the review has proofs of O1 to O4 (marked mine, not reviewed). Nussbaum 1970 and Hennion 1993 were not read, only descriptions of them.
