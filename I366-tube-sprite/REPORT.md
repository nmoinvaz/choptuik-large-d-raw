# REPORT: #366, the discs that leave lemma S's domain (branch `wip/i366-tube`, from 7b6d4df4)

Start 2026-12-23 04:23 UTC (`start.txt`), report written 05:25 UTC. About 1 h of the 5 h cap.

## Verdict

**The gap is closed by t5's route, at the same u\* = 0.00919681.** Lemma L′ and Theorem F′ now read lemma S's tube only at
points of the path, which lies in D by an exact test. Nothing is expanded in Δ. A per-panel perturbation lemma (Lemma Π, proved
by hand in 17.6) carries the tube, the series tail and the second-order terms as an entrywise perturbation E of the panel system.
Status: *certified, conditional on Braaksma's theorem* (python-flint; Lemma Π by hand). No other hypothesis is left in §17.

The numbers moved slightly, all downward (so 17.1's e^{79.60} and e^{58.301} still hold):

| quantity | disc code (stored) | path code (new records) |
|---|---|---|
| ε_flow (L′) | 0.08567670698708 | 0.08567670701670 |
| raw label ball radius, largest entry | 4.542×10⁻³ | 4.542×10⁻³ |
| Σ x_Φ/u\*, K_f | 17404.7 | 17055.2 (−2.0%) |
| Σ x_Φ/u\*, polydisc box | 31383.2 | 29770.6 (−5.1%) |
| x_end, K_f (P−, P+, Φ−, Φ+, C−2, C0, C+2) | 20.62, 19.55, 98.46, 61.61, 9.97, 10.52, 9.90 | 20.16, 19.09, 96.54, 60.32, 9.59, 10.14, 9.52 |
| ln C_E | 67.9528 | 67.9325 |
| ln n₀ (grid 0.05) | 79.60 | **79.55** |
| ln C₇ | 58.3015 | **58.2812** |
| largest entrywise E on a panel of F′ | 3.56×10⁻⁷ | 3.73×10⁻⁸ |
| largest ε_G (F′ K_f; box; L′) | none | 6.9×10⁻⁵; 1.1×10⁻⁴; 3.2×10⁻¹⁴ |

The F′ sum is lower because the old radius took the sup over the disc and the polydisc together; the new one takes the series tail
from Y_N alone (disc) and the state perturbation at path points only. The tube itself (≤ 2.7×10⁻¹⁶ on the path, 1.2×10⁻¹⁶ now) was
never what set the radius: the bootstrap ball W (wpad 2×10⁻¹³) was.

What I read from A_certify.md and did not rederive: lemma S's weighted ball is a ball of functions on the **closed** D (so the
bound holds on the real segment, where Im(1/z) = 0), as the task states. The Groenwall part of §2 (L2, identification) is §2's
and was not touched.

## Commits (`git format-patch 7b6d4df4..HEAD` in `~/out366v/patches/`, 6 files)

```
345a8ea8 b5_flow, b5_labelflow: the tube is used on the path only (--tube=path)
4c4574a5 b5_flow, b5_labelflow: planted check, controls, chain C records
6693db69 proof: B_chain.md 17.6, the tube on the path only; records of chain C
0b93578b b5_flow: --tube=path ends the last arc at arg z = 0 exactly
e85ee40c proof: B_chain.md 17.6 status; flow of section 16 with --tube=path
6d81e5f5 proof: B_chain.md 17.6 says --tube=disc reproduces the stored records
```
(The hashes were rewritten once, to shorten two titles and wrap the bodies; `git log` is the truth.)

New files, json only: `b5_flow_cont_path_Kf_L79_u0.00919681.json`, `b5_flow_cont_path_L79_u0.00919681.json`,
`b5_labelflow_path_u0.00919681.json`, `b5_jump_cont_path_Kf_L79_u0.00919681.json`, `b5_jump_cont_path_L79_u0.00919681.json`,
`b7_ift_cont_path_Kf_L79_u0.00919681.json`, `b5_flow_path_u0.00850084.json` (§16's flow, path code). Edited: `proof/B_chain.md`
(section 17 only), `solver/proof/b5_flow.py`, `b5_labelflow.py`, `check_la_sites.py` (3 entries for `pertcheck`: double-precision,
feeds no stored output).

## What the code does

- `b5_flow.py`, `b5_labelflow.py`: `--tube=path|disc`. Default `path` for `--cont` and in `b5_labelflow.py`; `disc` is the old code
  and the default of `b5_flow.py` without `--cont`, so §16's commands give what they gave. I reran `--tube=disc` for chain C: `b5_labelflow.py
  --tube=disc` and `b5_flow.py --cont --tube=disc` (K_f, fine pieces, 296 s) agree with the stored `b5_labelflow_u0.00919681.json` and
  `b5_flow_cont_Kf_L79_u0.00919681.json` in every key but the time (bit for bit; x_end sum 17404.703872465085). The polydisc flow's disc rerun was not made.
- Exact test of D (`in_domain_polar`, `in_domain_point` in `b5_flow.py`): the cone {Im(1/z) ≤ 0, Im(1/z) ≤ Re(1/z) − U₀},
  U₀ = √2/r_p², in ball arithmetic on every panel, on the path itself. Margins: γ′ 0.9413 (U₀ρ/(cos θ + sin θ), at the corner r₁),
  real segment 0.654. The panels are still the ones the cover built (so the numbers compare); the cover no longer decides anything.
- Panel system X′ = X(Ā + E): Ā is the Taylor polynomial of B_N (exact), solved with the majorant remainder; the inverse X̄⁻¹ by the
  same recursion; ε_G = exp(∫7 radE ‖X̄‖‖X̄⁻¹‖) − 1 on 8 pieces, per panel; T and the forcing sums carry ε_G‖X̄‖.
- Steps 1 to 3 of the task: (1) done as above; (2) Lemma Π and its norm (row sum), stiff rows handled by using it inside one panel
  (‖X̄⁻¹‖ ≤ 20.6 in L′, 8.9×10³ on the arcs of F′); (3) the list of every use of Δ is in 17.6, with one note: the B5(1) cell at
  z = 0 is a complex square holding points of Im z < 0, but it only encloses the values on the sector (no Cauchy estimate), so it is
  not a use off D. §16.2 (3)'s disc was the only use that needed a disc.

## Commands, exit codes, decisive lines

All from `~/w366v/solver/proof` unless said, under `nice -n 10`. Logs in `~/out366v/` (not in the repository).

| command | exit | decisive line |
|---|---|---|
| `b5_flow.py pertcheck` | 0 | observed 1.972e-03, bound 8.317e-01 (ratio 0.0024) |
| `b5_flow.py pertcheck --mutate=pertdiv` | 1 | ratio 2.37: caught |
| `b5_flow.py --cont …` chain C, K_f box, `--node=0.1 --nodearc=0.002` (345 s) | 0 | Σx_Φ/u\* = 17055.2, checks: PASS |
| same, `--boxre=1.01e-6 --boxim=1e-6` (348 s) | 0 | 29770.6, checks: PASS |
| `b5_labelflow.py --ustar=0.00919681 --z1=0.0005 --dU=6 --box=1.2e-9 --rp=0.141` (207 s) | 0 | ε_flow = 0.08568, checks (a)(b)(c) PASS |
| `b5_jump.py --cont …` K_f; polydisc | 0; 0 | C_E = e^{67.9325}; e^{68.4895} |
| `b7_ift.py --rp=0.141 … --step=5` | 0 | n₀ = e^{79.55}, C₇ = e^{58.281} |
| `b5_labelflow.py --tube=disc …` (207 s) / `b5_flow.py --cont --tube=disc …` K_f (296 s) | 0 / 0 | same as the stored records, bit for bit |
| `b5_flow_review.py flow --record=b5_flow_cont_path_Kf_L79_u0.00919681.json` | 0 | true/x_end ≤ 0.248 (Φ 0.041, 0.065); trace points ≤ 0.999 |
| `b5_flow.py --tube=path` (§16 flow, u\* = 0.00850084, rp 0.14) (546 s) | 0 | 8602.42 against 8605.13, checks: PASS |
| `check_numbers.py --selftest` (from the repository root) | 0 | 33 of 33 input mutations rejected; 6 of 6 own precisions needed |
| `wrap_prose.py --since 7b6d4df4` | 0 | 0 of 160 files gained prose lines over 120 |
| `proof_status_lint.py` | 0 | 0 lines listed |
| `check_links.py` | 0 | 1690 links, 0 broken |
| `make_doc_index.py check` / `write` | 0 / 0 | pass (write changed nothing) |
| `check_la_sites.py` (solver/proof) | 0 | 0 left, 0 stale (3 entries added for `pertcheck`) |
| `check_csv_makers.py` | 0 | no CSV added |

Controls, chain C, pieces 0.5 and 0.01 (exit 1 = caught). **`b5_flow.py --cont`:** `--mutate=pathout` 1 (panel 110 from 0.0163 to −0.02 is
not in D), `dropPF` 1 and `dropCC` 1 (Jacobian check, error 1), `fastsign` 1, `noC` 1, `q10` 1 (sup ratio 9.98), `droppanel` 1, `ball1` 1
(XBALL 1.13e4 against 2.26e4), `--ustar=0.0093` 1; new `--mutate=tube1e12 --base=…` 1 (the ball moved: refused, ε_G = 7.8e21 with radE 0.026 and
‖X̄⁻¹‖ = 7.8e3), `--tubefac=1e6` 1 (Σ 18429.3 against 18379.2, +0.27%). **`b5_labelflow.py`:** `pathout` 1 (segment not in D), `dropP` 1, `sign` 1,
`eps1` 1, `--tube=disc --mutate=cover` 1 (panel 313 leaves the cover), new `tube1e12 --base=…` 1 (ε_flow 24.8 against 0.0857), `--tubefac=1e6` 1
(+1.2×10⁻⁴). Unmutated runs exit 0. Two runs of each F′ flow (the coarse trial and the final) agree in every key except the time (bit for bit).

## Forecast scored

`forecast.md`: written 04:31 before any run of the new code. Every number came out inside its band except one: I forecast the same grid
point 79.60 within ±0.05 and got 79.55, one grid step lower (inside the ±0.05, not the same grid point). Not forecast: the polydisc sum fell
5.1%. Run times were as forecast (flows 345 s, label 207 s).

## Not done

- **No independent second implementation of the path code.** The checks are: the planted check of Π (`pertcheck`, with its control), the
  review's independent flow (`b5_flow_review.py flow`) staying below the new record, the unchanged internal checks (x ≥ actual |Z₁| min
  1.184, forcing ≥ true min 2.557, Jacobian 7×10⁻²¹, sampled |B| ≤ sup 0.998), and the double-precision label flow (1.4×10⁻⁸ inside the ball).
  The bound of Π is ~400× above the planted truth (norm-wise, worst alignment), which is slack, not a failure.
- §16's chain (u\* = 0.00850084, `--tube=disc` default without `--cont`) was not rerun past the flow: B5(2), B7 and the records stay as they were.
  The flow in path mode agrees (8602.4 against 8605.2). So §16's e^{84.60} is *not* covered by 17.6 (I deleted the sentence of 17.1 that
  said it was the threshold without the hypothesis, which was wrong: §16's arcs also have discs below the axis).
- `b5_jump.py`, `b7_ift.py`, `b5_label.py` have no exact test of D of their own; they read records. The two scripts the task names have it.
- README.md, PROOF.md, proof/C_selection.md, proof/B3_scope.md, notes/P7_scope.md, notes/PROOF_QUEUE.md, FINDINGS.md F859,
  check_numbers.py, data/float64_audit.csv still quote e^{79.60} / e^{58.301} (and some e^{84.60}); those hold, not edited. t5 decides whether to move to 79.55.

## Anything wrong in the notes

- **B1_flow_review.md finding 3 (a missing 1/sin φ in F′ (b)):** I did not find it in the current text of 17.3 (both terms carry 1/sin φ) or in the
  code (`xvth`). It may have been fixed after the review. Finding 4 (the split of the 5.00 sums to −5.01; the last item should be −1.21) is
  still in 17.1; not touched (not in the task).
- 17.1 said §16's e^{84.60} was the threshold without the hypothesis. Wrong for the same reason (see above); the sentence went with the paragraph.
- 17.5's controls and 17.1's table (columns A, B, C) describe the disc records; they are correct for `--tube=disc`.
- `b5_flow.py`'s docstring said the series discs are kept inside |z| ≤ 0.0091446 (the r_p = 0.14 number); rewritten for both modes.
- `check_numbers.py --selftest` prints `float64_audit_fresh: 1 audited rows … whose margin is not margin(unit, quoted, err): [('b7_flow_chain', 'ln n0')]`.
  It concerns the stored 79.60 row, which I did not touch; I did not check whether it also prints at 7b6d4df4.
- In the non-`--cont` mode the last arc's end is the ball 0 ± 1e-58, which no exact test can certify. `--tube=path` now closes it at 0; `disc` keeps the ball
  (bit for bit as stored).

## Proposed findings row (≤ 400 characters)

*certified, conditional on Braaksma's theorem*: Lemma L′ and Theorem F′ of B_chain.md §17 (M = 1, u\* = 0.00919681) read lemma S's tube only on the path, which lies in D, with a perturbation lemma in place of the Cauchy discs that left D. n ≥ e^{79.55}, |p_n − p\*| ≤ e^{58.281}/n (e^{79.60}, e^{58.301} still hold). `b5_flow.py`, `b5_labelflow.py` `--tube=path`; #366.

## Proposed issue comment

#366: the gap of B_chain.md 17.1 (lemma S bounds Δ = Y⁺ − Y_N only on D, the Cauchy discs of L′ and F′ left it) is closed at the same u\*.
Δ is no longer expanded. On a panel X′ = X(Ā + E): Ā is the exact Taylor polynomial of the Y_N-Jacobian; E (series tail of B_N from Y_N alone,
tube and bootstrap ball, Cauchy in the state, at path points) is carried by Lemma Π, X = G·X̄, ‖G − I‖ ≤ exp(∫7ε‖X̄‖‖X̄⁻¹‖) − 1, used inside one panel.
Both scripts test every panel against D (the cone Im(1/z) ≤ 0, Im(1/z) ≤ Re(1/z) − U₀) in ball arithmetic: γ′ 0.941, real segment 0.654 of the limit.
Chain C rerun: ε_flow 0.0856767070 (unchanged), Σx_Φ/u\* 17055.2 (was 17404.7), ln C_E 67.9325 (67.9528), ln n₀ 79.55 (79.60), ln C₇ 58.2812 (58.3015).
Controls: 9 of `b5_flow.py`, 7 of `b5_labelflow.py`, the planted check of Π, and the tube × 10¹² moves the ball (F′ refused, ε_flow 24.8). The review's
independent flow stays below the new record (≤ 0.999 at the trace points). §16's records are still the disc code: not covered (its flow in path mode
gives 8602.4 against 8605.2; B5(2) and B7 not rerun). No independent second implementation of the path code. Branch `wip/i366-tube`, 6 commits.
