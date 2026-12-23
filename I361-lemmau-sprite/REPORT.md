# Report: independent review of Lemma U and L1 to L5 (#361)

Started 2026-12-23 18:04 UTC, finished 18:46 UTC (cap 7 h). Branch `wip/i361-lemmau-review` in `~/w361v`, patches in `~/out361v/patches/`.

## Verdict
**Lemma U and L1 to L5 hold as written, in the model of 10.10.4 and given 10.10.2's sups. I found no failing step.** An independent
implementation (`solver/proof/lemmau_second.py`, no `route3_*` import) reproduces Crude's CSV to 1.0×10⁻⁵ for every odd ν ≤ 151,
the closing step's table of 10.18.1 (K = 6, 5, 4.5, 4.2 close; 4.15, 4, 3.5 do not), and log₁₀X = 115.61, 138.10 at ν = 253, 301.
Four statements are imprecise, none changes a conclusion:
1. The stated x_h = 0.27017 is rounded down. The base maximum is 0.27017024 (m = 5, X₅ = 14.1235526), so Lemma U as printed is
   false at ν = 5 by 8.9×10⁻⁷ relative. The stated v_h = 0.1593 fails the step's F(y) ≤ y (F gives 0.159325); 0.15934 holds.
2. "n_i fitted at ν = 1, 2, 3" is a proof only because every n_i has degree ≤ 2 in ν. Not stated; I proved it (sympy), with
   n₃ ≡ 0 and no ν² in n₂. `Crude.psi_bound` asserts only that a ball for n₃ contains 0.
3. The κ constants and their gates start at j = 1; the j = 0 term is ≤ 1.2×10⁻⁵ of γX and never stated.
4. Loose: Ψ 18.10ν vs 10.88ν provable (7.32ν true); κ 0.5068 vs 0.4243; T₁ used where T₂ suffices. K_min is 4.189 with the note's
   constants, 4.033 with mine.
Only numerical: 10.10.2's sups beyond l, j ≈ 1500 (I did not redo the grouped bound); the tables.

## Commits (`git log aef65720a..HEAD`)
0f87a1ec lemmau_second: exact tables, own sups, own Crude; 9bd2c564 closing step, gates; b6d1e353 gates, controls; 5cdbdfc2 proof: independent
review; e42c80e7 software index; dde9f5a6 review with the physical-code check.
Files: `solver/proof/lemmau_second.py`, `proof/lemmaU_review.md` (107 lines), `solver/proof/check_la_sites.py` (one exemption), `SOFTWARE.md`.
Also `~/out361v/derivation.md` (Part 1, its own git repository; committed before opening `route3_super.py`, but I had read the condensed
text of 10.17.2 and 10.18.1 first; stated in the file).

## Commands (from `solver/proof`, `nice -n 10`; logs in `~/out361v/final/`; script `final/run_all.sh`)
| command | exit | decisive line |
|---|---|---|
| `lemmau_second.py --exact 61 1000 2600 OUT.csv` | 0 | ν = 61: peak 1.67524e-41 at l = 20, equals the author's to 1.5×10⁻⁶ |
| `--exact 41 2000 2600` | 0 | peaks differ from J = 1000 by 2×10⁻⁷ to 6×10⁻⁷ (O(1/J)) |
| `--gates OUT.npz 61` | 0 | Crude/peak min 18.08 (ν = 3); Lemma U/peak min 20.80 (ν = 3); pointwise min 3.85 (ν = 3, l = 2) |
| `--gates ... --mutate=noGX` | 1 | ς gate 1.296 at ν = 3, l = 0 |
| `--consts` | 0 | CSV = my note-mode value to 1.01×10⁻⁵; sharper mode below CSV 1.07× to 17.9× |
| `--consts --mutate=noGX` | 1 | CSV equals mine: worst \|ratio − 1\| = 1.05×10⁴⁹ |
| `--closing 4.2` | 0 | note: (0.27017, 0.15933, 1.4858), K_min 4.189; mine (0.24296, 0.10775, 1.3890), K_min 4.033 |
| `--closing 4.0` | 1 | neither version closes |
| `--closing 4.2 --mutate=theta1` | 1 | x_h → 10²⁸ |
| `--closing 4.2 --mutate=pair_half` | 1 | P_ee 0.569 < exact 0.833; T₁ 0.889 < 1.657 |
| `--closing 4.2 --mutate=kappa_half` | 1 | all four κ gates fire |
| `--psi_identity` | 0 | degrees in ν {2, 2, 1, −1, −1}; ν² coefficient of n₂ = 0 |
| `--physical amp_flint_K9_J600.json ex_J1000.csv` (tol 1e-5) | 0 | ν = 3, 5, 7, 9 rel diff 5×10⁻⁸, 7×10⁻⁸, 1×10⁻⁷, 3×10⁻⁶ |
| same with `--mutate=phys_off` | 1 | −1.0×10⁻³ |
| same with the J = 300 file (tol 1e-6 in `run_all.sh`) | 1 | ν = 9: −3.9×10⁻⁵; at J = 600 −3.3×10⁻⁶ vs the author's model (12× per doubling of J) |
| `amp_flint.py 1.0 9 300 640` / `1.0 9 600 800` | 0 / 0 | physical f_ν^{(ν)}, 165 s / about 15 min |
Lints from the root: `wrap_prose.py --since aef65720a`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`,
and `check_la_sites.py` in solver/proof: all exit 0. No CSV is added (outputs go to a path argument).

## Notes on the controls
G_kX_m dropped: breaks the ς gate of (a) and the equality of (b). It does not break the final dominance in (a) (1.33 pointwise, 2.02 at
the peak). K = 4.0 also fails for my sharper version (K_min 4.033). Control "one pair-sum constant × 0.5" fires in the constants gate, not
in the closure (a smaller constant makes the closure easier).

## Forecast scored
Exact tables nu ≤ 61 at 2600 bits: forecast 15 min, took 164 s. J = 2000: forecast 25 min, 4 min. 1700 bits (first J = 2000 try) lost all
digits at ν = 29; the loss is about 60 to 100 bits per order. Physical K = 9, J = 600: forecast 15 min, took about 17.

## Not done
Grouped bound of 10.10.2 beyond l, j = 1500; the base beyond ν = 61 against exact tables of mine (the author's reach 151, Crude/peak ≥ 18.08);
the physical comparison for ν ≥ 11; Lean items (r_m increasing is elementary; Lemma C is the note's); any change to the notes.

## Wrong or loose in the notes
10.18.1 table: x_h, v_h rounded down (above). 10.10.4 says r_m increasing is "asserted in arb for m ≤ 200"; it is elementary for all m
(r_m ≥ m + ½; the derivative inequality holds for m ≥ 2; r₁ < r₂ explicit). 10.18.1 item 5 gives no reason for the fit. Part 4 gaps are in
`lemmaU_review.md` section 4.

## Proposed findings row
Lemma U (sup_l \|u_ν\| ≤ x_h 4.2^ν/ν², odd ν ≥ 3) and L1 to L5: *certified* in the model of 10.10.4 given 10.10.2's sups; independent second implementation (`lemmau_second.py`) reproduces Crude's CSV to 1e-5 and the closure (K_min 4.189 with the note's constants, 4.033 with sharper ones); stated x_h, v_h rounded down (0.270171, 0.15934); model matches amp_flint at ν = 3 to 9.

## Proposed issue comment
Independent review of Lemma U and L1 to L5 (proof/lemmaU_review.md, solver/proof/lemmau_second.py, branch wip/i361-lemmau-review). No step fails. A second implementation with no route3 import reproduces Crude's CSV (1e-5, ν ≤ 151), the closure table of 10.18.1 and log₁₀X at ν = 253, 301. Exact tables for ν ≤ 61: Crude dominates the peak by ≥ 18.08 (ν = 3), Lemma U by ≥ 20.80, pointwise by ≥ 3.85. Findings: the stated x_h = 0.27017 is below the base maximum 0.2701702 (m = 5), so Lemma U as printed is false at ν = 5 by 9e-7; v_h = 0.1593 fails F(y) ≤ y (use 0.15934); "fitted at ν = 1, 2, 3" is an identity (degree ≤ 2 in ν), now proved by sympy. K_min is 4.189 with the note's constants and 4.033 with provable sharper ones. The model equals amp_flint's f_ν^{(ν)} at ν = 3 to 9 (J = 600). Open between the model and |ω* − ω_M|: orders above ν, one ω only, ν > 351, the root shift.
