## 15. Status of the count of growing modes

Status words as in AGENTS.md. *Trusted* names code or an input that is not proved here. Everything below is for the
second echoing solution at D = ∞, the centre `centre_36_m131.json`.

| ingredient | status | trusted code, or hypothesis | where |
|---|---|---|---|
| Lemmas 1 to 6, T, Q, L | *proved* | exact arithmetic | §2, §9 |
| Lemma D (the true fields enter only through the plain r_t), Lemma Ω | *proved* | the norm of `nk_point.py` (§10.1); input r_t = 1.37×10⁻²⁰ of [A_all_second_nk.md](A_all_second_nk.md) §8 and its join: *certified* there, the join not re-checked by the second review (its finding 8) | §10.2, §10.3 |
| Lemma H2x (a power weight for the true solution) | *proved*; constants from float64 `mode_cut.py h2x`, *checked in balls* by the review (θ_hh, θ_low, s at five points, including x = 1.25, J = 110, the one used: s 9.2×10⁻⁷ against the note's 2.2×10⁻⁶) | used only by t5's ball run, through the envelope | §10.4 |
| Lemma E (H3), the centre's fields beyond the stored powers | *proved*; its float64 values *checked in balls* (`majcheck`; the review's `lemmaE`) | the centre only | §11 |
| the crop of the ball fields at \|μ\| = 215 | *checked in balls* by the review's `trunc` (remainders 10⁻³² against the allowance 3×10⁻²⁵); not proved | `TRUNC` = 1000 | §9 |
| H1: evolution family, M compact with M X ⊂ X_∞, the log-norm bound, the count of the Riesz projection | *proved* (Dyson series, Lemma Mom, Lemma γ); no cited theorem; constants *checked* by `ball_ident_check.py dyson`, `moments`, `weights` | the profile μ for the log norm (float64 code below) | §12 |
| float64 majorants of `mode_tail.py` (series, entries, d, Δ, allowances; the factors 1 + 10⁻⁹, 1 + 10⁻¹²), numpy `eigvalsh` and SVD norms with their 10⁻⁹ margins | *trusted code*; series, entries and d checked in balls by the first review, the extension, the slack series and the slack matrix there and here | python-flint, FLINT 3.6.0 | §9 |
| the ball run at r₁ = e^(−0.1π/ω), J = 80, N = 101: left side 3.154×10⁻³ < 1, 5 outside (5.2114 twice, 4.4639, 2.1128, 1.0) | run made by t5 (`go2.log`, sol2_cert) | the rows above | §9, [raw `go2.log`] |
| **the count: exactly five eigenvalues of the monodromy M outside \|z\| = r₁, with multiplicity** | ***certified***, with the trusted code of the rows above; rests on Lemma H2x through the envelope of the run (see below) | the rows above | §9 to §12 |
| Lemma I: eigenvalues of M ↔ modes in 𝒫, with multiplicity and Jordan structure | *proved* (M compact: §12; regularity Lemma R); checked by `ball_ident_check.py jordan` | none beyond H1 | §13 |
| the exact modes λ = 0, 1, 2 | *proved* (symmetry, algebra on the equations: A_all_modes_second.md §2) and *checked* (residuals 7×10⁻¹³ at the centre) | the centre | §13.4 |
| **five modes with Re λ > −0.1, with multiplicity (λ = 0, 1, 2 and two more)** | ***certified*** (the count, Lemma I) | as the count | §13 |
| the count at r₂ = e^(0.5π/ω): exactly four outside | **TODO(t5)**: *conditional* on t5's run (`--circle=0.5 --want=4`); float64 forecast 4 outside, left side 8.4×10⁻⁴ | as the count | §14 |
| **three growing modes (Re λ > 0) besides the two shifts, with multiplicity** | *conditional* on the run at r₂ and nothing else (14.3) | the run at r₂ | §14.3 |
| completeness (the growing perturbations are spanned by the modes); Theorem M (D large) | not claimed here; Theorem M is *proved* conditional on the count at D = ∞ | A_all_spacetime_review.md | §13.4 |

**What the count rests on besides the code.** t5's ball run used the slack of Lemma H2x, an envelope
s_j = r_t min(1, e^(−0.2231(j − 147))) with the weight e^(a_f(a + 1)) of `ga` in the tail's Gershgorin bound. The
certificate cites that run. Its envelope is valid for the true solution by Lemma H2x. §10.5 gives the other two ways to
state the same count: the float64 run with the certificate's flat r_t and the unneeded weight dropped (the same count,
left side 2.463×10⁻³ to every digit, d lower by up to 0.109, Δ larger by at most 3.5×10⁻⁶ relative in a component,
`flatdom`), which uses no H2x and is float64; and a ball run in that configuration, which is not made and would remove
H2x from this table (it needs `tail_terms` without the weight, a change of `mode_tail.py`, and the reassembly of the
profile and η: 2.3 core hours with the stored steps). Until it is made, the count is *certified* given H2x, which is
*proved* with its constants checked in balls.

**What would change a status.** A failing check in `ball_ident_check.py` or a different count at r₂ in t5's run. The
three exits of the report: sd ≠ 4 at r₂ contradicts the float64 spectrum (A_all_modes_second.md, the second solution);
a left side ≥ 1 at r₂ leaves the count of five standing and the two multipliers unlocated.
