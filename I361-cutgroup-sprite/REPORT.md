# #361: the cut tails in B2's multinomial identity, a lemma for every order (report of the session `I361-cutgroup-sprite`)

Started 2026-12-23 15:08 UTC (`start.txt`), report written 16:40 UTC. Branch `wip/i361-cutgroup` in `~/w361r`, patches in `~/out361r/patches/`.

## Verdict

**The group statement is true and I proved it.** For every odd ν ≥ 203 (so for ν ≥ 553), n ≥ 2 odd orders m_i ≥ 101 with Σm_i ≤ ν and
every L < L0(ν), the n-fold convolution of the tails (slot below L0(m_i), U_m t_l e^{γl}/(Cq^{m/2}w_m) from L0(m_i)) is at most
ũⁿ(κ₀e^γν²)^L/L!. Written in `proof/lemmaZ_cut_group.md` (104 lines). Status: *proved* (by hand; the exponent lemma E by a branch
and bound in arb, plus hand proofs for y < 10⁻⁸ and y > 0.999), **given the level gate** G: U_m t_{L0(m)} ≤ 10^{−9.65}T_m(L0(m)) for every
odd m ≥ 101 (checked here for m ≤ 6001 from the tables, min 9.65026 at m = 101; beyond, 10.19.3's "f rises"). The proof was not
independently reviewed; two things were run against it that share nothing with its algebra: the direct group convolution and the
cut part subset by subset (below).
- **No step of the sketch failed.** Corrections: ε_j *falls* with l (ratio ≤ 1; the sketch says "grows by the ratio ≤ 1"), and the e^γ in
  its ratio cancels because the cut profile carries e^{γl}. Step 5 needs no induction: (L1) and Vandermonde's identity merge the cut
  tails (the cost is a polynomial Φ_k). Step 6 uses weights 1/(n·binom(n,|S|)) and the gap Φ(Λ_S) ≤ 1 − ρ^L.
- **The margin is the gate, at one place.** For S = all tails with ν − m_S = 1 the margin of the proof's inequality (F) is 45.4 nats =
  2 × 22.2, the gate alone (−40.5 with the gate 10⁹). With the true Σy_j² it is 400 to 411. Everywhere else it is hundreds of nats
  (single cut tail: max ln(cut part / gap) = −329 at ν = 553, −347 at 737, −367 at 1437).
- **Consequences for 10.19 / 10.20.** B2′/D′ = 1.6×10⁻²⁴ is unchanged (the lemma is the inequality 10.19.1 and 10.20 item 5 use; it changes
  no number). Lemma Z is closed again for every odd ν ≥ 553 and every l < 1.81ν, with the group bound no longer an assumption.
  Hypotheses left (10.20's verdict minus the group bound): the model of 10.10.4; 10.10.2's sups; L1 to L5 of 10.17.2 (exact orders
  at l ≥ 2910); H1 and Lemma U (10.18.1; U_m for m > 351, and the gate G for m > 6001); Crude's levels (m ≤ 351); the envelope past
  l = 2890 (N₀ = 99). My lemma adds none: its inputs are G and r_l ≤ l + 1 (proved).

## Branch (base c41f5b65b)

| commit | what |
|---|---|
| 844d739d | route3_cut_group: facts and slot checks |
| d2ccdc49 | route3_cut_group: lemma E, closed bound and the direct group check |
| b2ab2eec | proof: lemmaZ_cut_group, first text |
| 1bbecdef | check_la_sites: exempt route3_cut_group.py (the lint requires an entry for every new script) |
| 1cc0de23, 7dfaaeee | route3_cut_group: stop a mutated run at its first failing check; report where the rest factor matters |
| c0b20b9c | proof: lemmaZ_cut_group, results and notes on the sketch |
| 835d07ad | route3_cut_group: cut part subset by subset; the mutation reaches the pool workers |
| 517518ea | proof: lemmaZ_cut_group, the cut part against the bound subset by subset |
| (last) | proof: lemmaZ_cut_group, corrected ranges in the check table |

`SOFTWARE.md` was rewritten by `make_doc_index.py write` (its folder list); `check_la_sites.py` got one EXEMPT entry. No other file of the
repository changed. P6_route3.md and lemmaZ_review.md are untouched.

## Commands (from `solver/proof`; tables `~/out361r/tab/crude351.pkl`, `t99_2910.pkl` = `~/out361q/tab/t99_2910.pkl`; logs in `~/out361r/I361-cutgroup-sprite/`)

| command | exit | decisive line |
|---|---|---|
| `route3_super.py --crude_cache 351 crude351.pkl` | 0 | 51 s |
| `route3_cut_group.py --all t99_2910.pkl crude351.pkl --procs=4` (`all_final.log`) | 0 | every `==` line ok; 16:23, about 21 min |
| inside it: `gate` | ok | min over odd m ∈ [101, 6001] of log₁₀ T_m(L0)/(t_L0 U_m) ≥ 9.65026 at m = 101 |
| `facts` | ok | r_k ≤ k+1 for k ≥ 8 (cubic coefficients 135.7, 110.7, 19.4, 1); κ₀ = 3.286963 > c² = 3.2761; ξ = 0.9983463 |
| `slots` | ok | ln cut/slot_ν ≤ −644 (ν = 553), ≤ −994 (1437, m = 101); slot_m exceeded from l = 251 (m = 101) … 1362 (501); Lemma 1: max ln(ε/bound) = −0.0006 (m = 101) |
| `stirling` | ok | 2×10⁵ random integer sets: ln summand − (qE + ln(q/Λ) + 0.001) ≤ −0.0035; E − T ≤ −0.0006 |
| `lemmaE` | ok | E − T(y) < 0 on 72 261 boxes, y ∈ [10⁻⁸, 0.999] (arb, 200 bits); without (1−y)² the exponent is positive from y = 0.51 |
| `closed` | ok | every (k, m_S) at ν = 203, 553, 737, 1437, and lattices to 10³⁰⁰ + 1: min margin 45.40 … 45.43, always at k = 2, S = both tails, T = 1 |
| `direct`, n = 2, every composition | ok | ν = 553, 737, 1437: 7832, 18090, 95790 pairs; group ≤ bound (to 1.4×10⁻¹¹); max ln(group/slot) = −53.8, −40.9, −21.2 (L ≥ 150) |
| `direct`, n = 3, 4, coarse grids | ok | n = 3: 53, 133, 470 configs; n = 4: 41, 144, 325 configs; max ln(group/slot) ≤ −73 |
| `direct_cut` | ok | the cut tails of each S convolved with the slots of the rest, against D_S: max ln(true/D_S) = −0.0006021 at S = {101}, L = 183 (tight, the gate); ln(r_S/(1−ρ^L)) ≤ −447 … −654 |
| `--all --mutate=slot` | 1 | `slots` FAILS: ln cut/slot_m up to +1888 (m = 501) |
| `--all --mutate=rest` | 1 | `lemmaE` FAILS at y = 10⁻⁶ |
| `--direct 553 --mutate=rest` | 1 | cut part of the bound / gap: ln = +117.6 (n = 2), +51.9 (n = 3) |
| `--all --mutate=gate` | 1 | `closed` FAILS: min margin −40.5 (ν = 203), −103.6 (ν = 553, k = 5) |
| `--direct 553 --mutate=gate` | 0 | not seen by `direct`: its slack is hundreds of nats (stated in the md) |
| `--all --mutate=tight` (gate 10^{−9.70}) | 1 | `gate` FAILS; `--direct_cut --mutate=tight` exits 1 too: ln(true/D_S) = +0.1145 |
| `wrap_prose.py --since c41f5b65b`, `proof_status_lint.py`, `check_links.py`, `make_doc_index.py check`, `check_csv_makers.py`, `check_la_sites.py` | 0 each | |

A bug found on the way: Python 3.14's pool starts workers with forkserver, so the first mutated `--direct` run did not apply the mutation
(its log said ok). `_init` now passes `MUT` and `EPS0`; every mutated log in the folder is from the fixed script.

## What is not done

- G beyond m = 6001 is 10.19.3's closed argument, not rechecked; Lemma U, Crude, H1 are inputs (shared with the review).
- The hand parts (Lemma E outside [10⁻⁸, 0.999], the cases of (F)) have no second implementation; (F) is checked in arb on the lattices
  above, not for every ν (the hand proof of (F) covers all ν; its constants are in the md).
- `direct` samples L (about 60 values per configuration, always including L0(m_i) − 1 … + 2) and starts at L = 150: below 183 no tail is cut
  and the group is the all-slot sum. n = 3, 4 are coarse grids; ν = 553, 737, 1437 only. No arb enclosure of the direct sums (float64 logs).
- No raw-data push (no credentials): copy `~/out361r/I361-cutgroup-sprite/` into the raw-data repository and run `make_index.py`.

## Wrong or loose in the notes

- 10.19.1 (and the sketch): see the correction already in 10.19. The wording it needs is in the md, last bullet.
- 10.19.1 writes ũ^{n−1}; every slot carries ũ, so the all-slot sum is ũⁿ(…): the lemma is stated with ũⁿ, the power the tails carry
  (the review's `cut_groups` uses 2·ln ũ for pairs).
- The review's `prof` divides the cut tail by ũ (`logamp` includes it): 2% smaller than here. Immaterial.
- 10.19.1 quotes "0.0112ν² > 7.24ν + 7.7" for (l+1)|a_l| ≤ κ₀ν²; κ₀ − c² = 0.01086 here (c = 1.81). The lemma does not use that inequality.

## Proposed findings row (363 characters; *proved* with the gate named)

Cut tails in B2's multinomial identity (#361, 10.19.1): n ≥ 2 tails of odd orders ≥ 101 with Σm ≤ ν, each its slot below L0(m) and U_m t_l e^{γl} beyond, convolve below L0(ν) to ≤ ũⁿ(κ₀e^γν²)^L/L!, for every odd ν ≥ 203. *Proved* (by hand; exponent lemma in arb), given the level gate U_m t_{L0} ≤ 10^{-9.65}T_m(L0) (H1, Crude, Lemma U). proof/lemmaZ_cut_group.md

## Proposed issue comment

The group statement of 10.19.1 holds and is proved for every odd ν ≥ 203: `proof/lemmaZ_cut_group.md`, `solver/proof/route3_cut_group.py` (branch `wip/i361-cutgroup`).
n ≥ 2 tails of orders ≥ 101, Σm ≤ ν, each its slot below L0(m) and U_m t_l e^{γl} beyond, convolve at L < L0(ν) to at most ũⁿ(κ₀e^γν²)^L/L!.
Proof: each cut tail against the slot of order ν (ratio ≤ (l+1)²/(κ₀ν²), the gate 10^{−9.65} at L0); several cut tails merge by Vandermonde;
Stirling gives the exponent E ≤ −ξy[ln(1/y) + (1−y)/2] (Lemma E, arb branch and bound, 7.2×10⁴ boxes), with the rest's own slots (1−y)² kept;
a weighted sum over cut sets closes against the gap 1−(1−202(ν−101)/ν²)^L. Margin 45.4 nats at the worst case (both tails cut, ν−m_S = 1: the gate alone), hundreds elsewhere.
Checked directly: every composition for n = 2 at ν = 553, 737, 1437, coarse grids for n = 3, 4; the cut part of each subset against the proof's bound (tight at m = 101, L = 183).
Mutations (cut tail ≤ slot of order m; (1−y)² dropped; gate 10⁹; gate 10^{−9.70}) all exit 1.
B2′/D′ = 1.6×10⁻²⁴ is unchanged; Lemma Z is closed for every odd ν ≥ 553 and l < 1.81ν given the model of 10.10.4, 10.10.2's sups, L1 to L5, H1/Lemma U, Crude's levels and the envelope past l = 2890.
Not independently reviewed. Wording for 10.19.1 is in the md. Raw logs: folder `I361-cutgroup-sprite` (copy pending, no credentials here).
