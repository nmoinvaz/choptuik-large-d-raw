# Report: independent review of the group bound for cut tails (#361), blind

Start 2026-12-23 16:49 UTC, end 2026-12-23 17:36 UTC (47 minutes of the 6 hours). No run was longer than 10 minutes (longest:
the 553 pairs, 49 s), so there is no forecast file.

## Verdict

**The group bound holds for every odd ν ≥ 203 and the proof in `proof/lemmaZ_cut_group.md` is correct as written, given G.**
No step fails. Five statements are wrong or incomplete as written, and none changes a conclusion:
1. Lemma E is stated for 0 < y < 1, but its ranges stop at y = 10⁻⁸ from below (ν > 10¹⁰ is in the statement). It holds there:
   max over x of E − T = −0.19283 y (mpmath, 900 digits, y = 10⁻⁸ … 10⁻³⁰⁰).
2. y = 1 (S = all tails, Σm_i = ν, e.g. ν = 303 with orders 101³) is outside 0 < y < 1. There R = 0, E = 0 = T(1), and (F) covers it.
3. "0.43T − ln(1.81T+1) ≥ −0.67" is false as a global inequality (minimum −0.6749 at T = 1.77). It is used for T ≥ 101 (38.2).
4. 22.22 is 9.65 ln 10 = 22.21995 rounded up; the count (k+2) ln(1/y) is one too many; r_l ≤ l+1 holds from l = 7, not 8.
5. "2.7k + 1.9": the sum of the proof's own intermediate bounds is 2.703k − 0.54. True cost is far lower; (F) covers every k.

- **Tightest point.** The cut part is tightest at ν = 203, orders (101, 101), L = 243: ln(cut part / room) = −227 (room = bound
  − uncut part). It falls with ν: −280, −329, −367, −380 at ν = 303, 553, 1437, 3001. The proof's own thin point (all tails
  cut, Σ = ν − 1, margin 45.4 nats = the gate twice) is thin in the proof's bound (F), not in the claim: all-cut is −305
  (ν = 203) and −714 (ν = 1437) nats below the bound. The group claim survives every gate up to 10^56.6 (ν = 203) … 10^161.
- **Control that does not fire.** The gate replaced by 10⁺⁹ does **not** make the group claim fail (exit 0). It makes (F) fail
  (exit 1, −42 nats). I added gate10^120 (exit 1) for the claim. I predicted the e^{γl} control would not fail: exit 0.
- **G (Part 4): proved for every odd m ≥ 353** from f(353) = 10^51.97 (balls) and the closed step f(ν+2)/f(ν) ≥ 2.71 for odd ν ≥ 353
  (r_l ≤ l+1, c + 1/(ν+2) ≤ √κ₀ for ν+2 ≥ 334, (1+2/ν)^{2cν} ≥ 1360, q/K² = 0.00198), given Lemma U with K = 4.2. The check up to
  6001 is not needed. m = 101 … 351 is by Crude's levels (shared pickle): min 10^9.65026 at m = 101, as the first script.
- Part 1: my blind derivation is `~/out361s/derivation.md` (git repo `~/out361s`, committed 16:59, before opening the two files).
  It takes the same route (cut tail against the slot of order ν, vertex of the cut set, Stirling, entropy exponent) and stops
  at the same inequality, the entropy exponent E < 0 on three variables (a grid, not a proof). It needs from G one value at L0
  and from r_l: r_l ≥ l+½ (term ratio), r_l ≤ l+1, r increasing, (l+1)r_l ≤ κ₀ν². It missed the Vandermonde merge of several cut tails.

## Branch `wip/i361-cutgroup-review`

```
8a112731 lemmaz_group_second: mutations for --gate and --consts
c15e089b proof: independent review of the cut-tail group bound
b14eaa02 lemmaz_group_second: --crit, docstring
1839462b lemmaz_group_second: (F), constants, (L2) checks
c49c9156 lemmaz_group_second: Lemma E branch and bound on [0.5, 0.9991]
2619fb2c lemmaz_group_second: gate mode, per-mode NU lists
788c5cc5 lemmaz_group_second: group ratio in balls, pairs, multi, far, scan
```
Patches: `~/out361s/patches/`. Files: `proof/lemmaZ_cut_group_review.md` (100 lines), `solver/proof/lemmaz_group_second.py`,
`solver/proof/check_la_sites.py` (one exemption), `SOFTWARE.md` (generated count 205 → 206).

## Commands (from `solver/proof`, `nice -n 10 python3 lemmaz_group_second.py ...`; logs in `~/out361s/*.log`, `runall.txt`)

| command | exit | decisive line |
|---|---|---|
| `--pairs=203,303,553 --procs=4` | 0 | 553: 7832 pairs, ratio at L ≥ 1 ≤ 0.6985 (L = 1), max ln(cut/room) −329.2 |
| `--multi=303,553` | 0 | 285 configs at 553: ≤ 0.4696; cut −542.0 |
| `--far=1437` | 0 | 309 pairs, windows: cut −366.8, all cut −713.6 (L = 2600) |
| `--scan=203,…,3001` | 0 | ν = 3001: ratio ≤ 0.9343 (L = 1), cut −379.5 |
| `--gate=6001 crude351.pkl t99_2910.pkl` | 0 | min 9.65026 at m = 101; f(353) = 10^51.97; closed bound 2.7117 at ν = 353 |
| `--lemmaE` | 0 | 3875 boxes on [0.5, 0.9991], max(E) − T ≤ −6.6×10⁻⁸ |
| `--F` | 0 | 88178 points to 10³⁰⁰+1, least margin 43.739 (45.40 at ν = 203, k = 2, m_S = 202) |
| `--consts` | 0 | Stirling ≤ −0.00266; Φ ratio ≥ 1.373; 0.6148ν, 179.15k, 0.4525T; −0.6749 |
| `--l2` | 0 | max ln(r_S/D_S) = 0 (tight at L = Λ_S) |
| `--crit` | 0 | group bound holds to gate 10^56.6 (203) … 10^161.1 |
| mutations: gate1e9 (group / F), gate1e120, twice, nogamma | 0 / 1, 1, 1, 0 | nogamma predicted 0 |
| mutations: lemE_rest, lemE_T, l2_dec, gate_need970, gate_K10, consts_stirling, consts_063 | 1 each | |
| `wrap_prose.py --since origin/main`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `check_la_sites.py` | 0 each | |

## Not done

- Lemma E on y ∈ (10⁻⁸, 0.5) by my own boxes (a scan on 13 values of y only). The task named 0.5 ≤ y ≤ 0.9991.
- ν > 3001 by balls for the group itself (analytic through (F), Lemma E, and a lattice to 10³⁰⁰ + 1 for (F)).
- The tables, Crude's levels, Lemma U, the model, x₉₉ and the formula of r_k are shared with the first script (read, not rebuilt).
  Reading the shared pickles is the only file input of `--gate`.
- A triple/quadruple "all cut" column; (b) has no ν = 203 case (3 × 101 > 203).

## Wrong in the notes

- `lemmaZ_cut_group.md`: the five items above. Its checks table is otherwise reproduced (45.4 margin, 9.65026, 183, 179k, 0.6ν).
- `P6_route3.md` 10.19.3: "f rises for odd ν ≥ 551" is true from ν = 353 (f(353) = 10^51.97); f falls across 351 → 353 by
  51 decades (Crude → Lemma U), harmless.
- 10.19.1 writes ũ^{n−1} (the slots carry ũ each) where the lemma proves ũⁿ; B2 has room of 10²⁰ or more, so the factor 1.02 is
  irrelevant, and 10.19's correction paragraph already says "with ũⁿ". The wording should say which.

## Proposed findings row (≤ 400 characters; status words of AGENTS.md)

#361: the group bound for cut tails reviewed independently, blind first: *proved* by hand given G, every step and constant rechecked, five wording gaps, none changes a result. Balls over every pair at ν = 203, 303, 553, triples, quadruples and ν = 1437 windows: *certified* ratio ≤ 1, cut part ≤ e^−227 of the room. G for odd m ≥ 353: *proved* from f(353) = 10^51.97, given Lemma U.

## Proposed issue comment

Independent blind review of the group bound for cut tails (branch `wip/i361-cutgroup-review`, `proof/lemmaZ_cut_group_review.md`).
Verdict: the bound holds for every odd ν ≥ 203 and the proof is correct as written, given G; no step fails. Five wording gaps, none
changes a conclusion (Lemma E for y < 10⁻⁸ and y = 1; the −0.67 constant; 22.22; 2.7k). Second implementation in python-flint
balls: every pair at ν = 203, 303, 553, triples and quadruples, the 309 pairs with sum 1436 at ν = 1437 in windows of 60: ratio
≤ 1 everywhere, the cut part is at most e^−227 of the room. The proof's thin margin (45.4 nats, all tails cut) is thin in its
bound (F) only; the claim survives any gate up to 10^56.6. Lemma E re-boxed on 0.5 ≤ y ≤ 0.9991 (3875 boxes, margin ≥ 6.6×10⁻⁸).
G: the closed step proves it for every odd m ≥ 353 from f(353) = 10^51.97, given Lemma U; no check to 6001 is needed. Not rebuilt:
Crude's levels, Lemma U, the model (shared). The gate-at-10⁹ control fires in (F), not in the claim.
