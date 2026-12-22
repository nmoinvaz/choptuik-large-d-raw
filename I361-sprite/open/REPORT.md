# REPORT: #361, the two parts of (H2′) that route 3 had not bounded

Branch `wip/i361-open` in `~/w361g`, from origin/main b7b195bc. Started 2026-12-22 09:07 UTC (`start.txt`). Unit everywhere: (H2′)'s, U_ν = ν X̄_{ν−2}, X̄_μ = sup_l |x_{μ,l}|/|T^μ_l| = |x_{μ,0}|,
unless a line says "late".

## Verdict

(H2′) follows at ν = 3 to 13, in its own unit, for the model of §10.10.4, *conditional* on six named hypotheses (§10.12, under its verdict table); the measured inputs are *numerical evidence*.
Both open parts are now bounded.

- **i = 1 near end and de-mixing j⁻² terms, j ≥ j₀.** Seven terms, N1–N4 (near end) and M1–M3 (de-mixing). The identity ΔR_j/K = A_j + rest_j + list holds to 3.5×10⁻⁴⁰ relative (worst, ν = 11, j ≤ 200; bar 10⁻³⁰),
  A_j = 0 to rounding, five mutations (drop N4, drop M2, count N3 twice, rest from i = 1, drop the de-mixing lead) each exit 1. Bounded by L5 given ς_m (B8s) and measured envelopes (E1), (E2):
  per-step factor of the constant **×0.0111, 0.0137, 0.0141, 0.0143** at ν = 7 to 13 (truth ×1.3×10⁻³ to 2.4×10⁻⁴), against 4.36. In the late unit it grows ×540 to ×873 and fails, as the rest part does.
- **Tuned head j < j₀.** The lemmas as they stand (B8, B8s, B9's per-j form, B7h: L2 to L4, proved, any j ≥ 0) with the peak X_m **fail the unit: ×9.5, 12.8, 22.5, 38.6 per step** (ν = 7 to 13).
  The loss is the peak at l = 0, 1, 2, where the true size is the tuned constant. With |u_m(l)| exact for l < 3 and the peak beyond it passes: **×1.47, 1.44, 1.42, 1.41**, within 1.65 of the truth
  (×1.46, 1.45, 1.43, 1.41). The head is 53 to 101% the background input's de-mixing (ν = 3 to 17), |E_{ν−1}| times the total variation of ρ.
- **Whole Darboux sum**, head-dominated: bound ×1.47 to 1.41, truth ×1.46 to 1.41 per step. The rest part (B9) falls ×0.012 per step, as §10.11 said; the whole constant does not fall, it grows ×1.4.
- **Still open for every ν:** the tuned constants f_m and the peaks X_m of the inputs (so E_k, g^{(k)}_1, x_{m,0..2}). They are the measured tables. An induction in ν bounds the increments from them, but cannot
  produce them: x_{ν,0} is the 1% residue of two terms 100 times larger at ν = 13 (the ratio grows ×1.66 per step), which absolute values do not see.
  Conjecture C (θ_ν = |x_{ν,0}|/|x_{ν−2,0}| → 0.0085624) was tested at ν = 15, 17 with a K = 17, J = 300 run whose numbers were fixed first: θ_15 = θ_17 = 0.0085624, head/U = 0.0944, 0.130,
  |E_{ν−1}|/X̄ = 0.783, 1.165, all as forecast.

## Branch commits

```
eb8e0d91 notes: add P6_route3 10.12, the open parts of (H2') in its unit (#361)
5c986074 route3_open: add the small-number tests of L5 and the table recursion (#361)
77413e6b route3_open: add the head repair H_L, the probes beyond J and la.polyfit slopes (#361)
95599d57 route3_open: add the identity, end-term bounds, head and verdict modes (#361)
10066bb6 route3_open: add the exact list of uncovered terms and the rules (#361)
```

(`git format-patch origin/main..HEAD` is in `~/out361g/patches/`.) The last commit is the note, with SOFTWARE.md's generated file count; `check_la_sites.py` got its exemption in the third.

## Commands, exit codes and decisive lines

All from `~/w361g/solver/proof`, under `nice -n 10`, venv `~/venv/bin/python`. F = `~/out361g/tables_K13_J800_d75.json` (sha256 in `dump_sha.txt`), F17 = `tables_K17_J300_d75.json`. Logs are `~/out361g/<name>.log`.

| command | exit | decisive line |
|---|---|---|
| `route3_open.py --dump F 13 800` | 0 | `[642 s] wrote ...` |
| `route3_open.py --dump F17 17 300` | 0 | `[952 s] wrote ...` |
| `route3_open.py --identity tables_K13_J800_d75.json` | 0 | worst relative difference 3.45e-40 (ν = 11, j ≤ 200), bar 1e-30; A_j/lead 2e-43 |
| `route3_open.py --identity tables_K13_J800_d75.json --mutate=drop_N4` | 1 | ν = 11 difference 2.99 (ν = 3: unchanged, N4 = 0 there) |
| `route3_open.py --identity tables_K13_J800_d75.json --mutate=drop_M2` | 1 | ν = 11 difference 23.8 |
| `route3_open.py --identity tables_K13_J800_d75.json --mutate=dup_N3` | 1 | ν = 11 difference 6.86 |
| `route3_open.py --identity tables_K13_J800_d75.json --mutate=rest_i1` | 1 | ν = 3 to 11 differences 93, 34, 29, 30, 34 |
| `route3_open.py --identity tables_K13_J800_d75.json --mutate=drop_Ldem` | 1 | ν = 11 difference 44.9; abs(A)/abs(near lead) = 1 |
| `route3_open.py --lemmas tables_K13_J800_d75.json` | 0 | every small-number row exact ≤ bound; Prop D: measured ≤ bound, m = 3..11; table recursion 1e-73; telescoping 2e-55 |
| `route3_open.py --bound tables_K13_J800_d75.json` | 0 | C^end bound per step 0.01108, 0.01368, 0.01412, 0.01427 (passes 4.36); late unit 540 to 873 (fails); no gate violation |
| `route3_open.py --bound tables_K13_J800_d75.json --mutate=eps_small` | 1 | 5 VIOLATION rows, ν = 5 to 13 (N2, N3, M2 up to 3.0 times their bounds) |
| `route3_open.py --bound tables_K13_J800_d75.json --mutate=d_small` | 1 | 2 VIOLATION rows, ν = 5, 7 (M3 at 1.35 and 1.47 times its bound) |
| `route3_open.py --bound tables_K13_J800_d75.json --mutate=var_small` | 1 | 1 VIOLATION row, ν = 5 (N4 at 1.48 times its bound) |
| `route3_open.py --bound tables_K13_J800_d75.json --mutate=plant` | 1 | 6 VIOLATION rows, ν = 3 to 13 (3x bound added at five j) |
| `route3_open.py --head tables_K13_J800_d75.json` | 0 | head truth per step 1.459, 1.446, 1.428, 1.411; H_X 9.52, 12.8, 22.5, 38.6 FAILS; H_3 1.474, 1.445, 1.422, 1.406; no gate violation |
| `route3_open.py --head tables_K13_J800_d75.json --mutate=hsmall` | 1 | 6 VIOLATION rows (exact / bound 54 to 100) |
| `route3_open.py --truth tables_K13_J800_d75.json` | 0 | whole increment per step 2.1e-4, 2.8e-4, 3.8e-4, 3.2e-4 (unit of (H2')); late unit 10, 16, 23, 19 (fails) |
| `route3_open.py --verdict tables_K13_J800_d75.json` | 0 | parts table: bound steps rest 0.0117..0.0124, end 0.0111..0.0143, head H_3 1.47..1.41, H_X 9.5..38.6 |
| `route3_open.py --planted` | 0 | R = 3, 6, 1, 4.35, 4.37, 0.01 read back and classified as planted |
| `route3_open.py --planted --mutate=nonu` | 1 | R = 4.37 read as 7.28 and 0.01 as 0.0167: MISREAD |
| `route3_open.py --head tables_K17_J300_d75.json` | 0 | K = 17: θ_15 = θ_17 = 0.0085624; head/U 0.0944, 0.130; no gate violation |
| `route3_open.py --bound tables_K17_J300_d75.json` | 1 | ν = 17 envelope settled 0.881 < 0.9: row FLAGGED (exit 1); no term violation |
| `route3_open.py --verdict tables_K17_J300_d75.json` | 0 | rest ×0.0128, 0.0131; end ×0.0143, 0.0144; H_3 ×1.40, 1.40; H_X ×50, 56 |

Lints (from the root unless noted):

```
$ python3 wrap_prose.py --since origin/main
0 of 155 files gained prose lines over 120 since origin/main
exit 0
$ python3 proof_status_lint.py
proof_status_lint: 0 lines listed, 52 results in the reference
exit 0
$ python3 check_links.py
1661 links checked, 0 broken (40 in quoted proposal text, also resolved from the root); 0 split table rows
exit 0
$ python3 make_doc_index.py check
check: pass
exit 0
$ cd solver/proof; python3 check_la_sites.py
check_la_sites: 292 files (264 under solver/proof, 28 outside it), 1466 sites, 1466 exempt (132 in the 30 files of the claim of #1159, 1334 outside it), 0 left, 0 stale exemptions, 0 false premises
exit 0

```

`--bound F17` exits 1 by its own gate, not a violation: at ν = 17, J = 300 the envelope has not settled (0.881 of its maximum over l < 150, gate 0.9), so that row is flagged and not read.

## What is not done

- j > 800 for the end bounds is read from probes at j up to 1.6×10⁶ (within 0.1%), not certified. (B9's sups are certified, §10.10.2.)
- The first three coefficients x_{m,0}, x_{m,1}, x_{m,2} of every input are the tables' values; no ball-arithmetic enclosure of the tuned constants f_m was made (their fit error is 5×10⁻²⁹).
- Beyond ν = 13 only the K = 17, J = 300 numbers exist, and at ν = 17 the end-term row is flagged.
- Conjecture C is a conjecture. The closure of f_ν and X_ν is open.
- The raw-data repository was not touched (no credentials): `~/out361g/` holds the logs, the dumps (K = 13 and K = 17, 75-digit strings), `forecast.md` and the scripts that built the note; t5 should copy them to
  `I361-sprite/open/`. The note's "Logs, tables and the dump are in `I361-sprite/open/`" assumes that.
- Later orders (ψ term, log j powers), other ω, and the one-step class's own tuned variant (§10.5 items 2 to 4) are untouched.

## Anything wrong in the notes

Nothing I would call an error. Three statements were out of date or ambiguous, and I edited them in place with a pointer to §10.12:

1. §10.9.6 item 2 said the q′_m part (the i = 1 and de-mixing O(j⁻²) terms) "is not bounded": now "bounded in §10.12, under its hypotheses (E1), (E2)".
2. §10.11 (e) and §11.5 said the i = 1 and de-mixing terms and the tuned head "stay open" / "are not certified": now they point to §10.12, which bounds both (the head with and without the repair).
3. §10.11's "C₂(ν) falling ×0.012 per step" is the rest part alone. The whole constant, with the head, grows ×1.4 per step in the unit (below 4.36). §10.12.7 says so; §10.11 itself is unchanged.

Also: `solver/proof/check_la_sites.py` gained one exemption for `route3_open.py` (same as route3_late.py), and `make_doc_index.py write` changed one count line in SOFTWARE.md (155 to 156 files in `solver/proof/`).
At ν = 5 the first j = 10 of the end range reads l = 9 below Proposition D's i₀ = 10 (noted in §10.12.2); the tables cover it.

## Proposed findings row (≤ 400 characters, status *conditional*)

```
F836,2026-12-22,"Route 3: the two open parts of (H2') are bounded at nu = 3 to 13, in its unit. The i = 1 near-end and de-mixing j^-2 terms (seven terms, identity checked to 4e-40) fall x0.011 to x0.014 per step. The head grows x1.4 per step with three exact coefficients per input, x9.5 to x39 with their peaks. Conditional on the measured X_m, f_m and envelopes, open for every nu.",conditional,result,inner problem,#361,raw I361-sprite <hash>; main <hash>,
```

## Proposed issue comment

#361: both open parts of (H2′) bounded at ν = 3 to 13 in (H2′)'s unit, conditional on the measured inputs (note §10.12, `route3_open.py`).

- The i = 1 near-end and de-mixing j⁻² terms are seven terms (N1–N4, M1–M3), identity to 3.5×10⁻⁴⁰ at ν ≤ 11, j ≤ 200, five mutations fail. Bound C^end: ×0.011 to ×0.014 per step (truth ×10⁻³ to ×2×10⁻⁴), 4.36 allowed.
  Uses B8s's ς_m and measured late envelopes ε_m, d_m for l ≥ j₀ − 1; Proposition D (hand proof) shows those follow from the lower orders' increment bounds.
- Tuned head: the lemmas as they stand (peak X_m) fail the unit, ×9.5 to ×39 per step. Three exact coefficients per input repair it, ×1.41 to ×1.47 (truth ×1.41 to ×1.46). The head is mostly |E_{ν−1}|, the background input's de-mixing.
- Whole Darboux sum in the unit: head-dominated, ×1.4 per step. The rest part falls ×0.012; the whole constant does not fall.
- Open for every ν: the tuned constants and peaks (measured). x_{ν,0} is a 1% residue of terms 100 times larger at ν = 13, so no estimate by absolute values closes the induction. Conjecture C: θ_ν = |x_{ν,0}|/|x_{ν−2,0}| → 0.0085624;
  tested at ν = 15, 17 (K = 17, J = 300): 0.0085624, as forecast.
