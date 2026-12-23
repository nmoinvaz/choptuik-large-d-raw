# Report: review of B1_ustar.md (#366)

Started 2026-12-23 12:22 UTC, finished 13:05 UTC (`date -u`). Branch `wip/i366-ustar-review`, patches in `~/out366y/patches/`.
Write-up: `proof/B1_ustar_review.md` (90 lines). Code: `solver/proof/b1_ustar_rev.py`.

## Verdict (one status per chain)

| chain | u* | n0 | status |
|---|---|---|---|
| D | 0.00929296 | e^78.5 | **certified** (python-flint, Braaksma assumed), conditional on J1_lemma 8's inputs. Claim 1 holds. (M), Lemma C, the split are not used |
| A | 0.01050625 | e^73.0 | **conditional** on (M), not proved. Lemma C correct. G5 as written closes at L0 |
| B | 0.01199025 | e^67.10 | **conditional** on (M). Lemma C and the G5 split correct |
| C | 0.012996 | e^65 | **conditional** on (M). Lemma C and the G5 split correct |

- Part 1, Claim 1: holds. Every use of B5(1)'s constants in F', Lemma Pi, L', P, B5(2), B7 and J1 is at a point of the path (or
  the real cells, or a superset of them) with estimates in the state, in tau = eps/z at fixed z, or in p. No correction to D's n0.
- Part 2, (M): trivial for D (B8's rho_max = 0.0093 >= u*, one analytic Y+ on the sector). Not proved for A, B, C. The homotopy
  statement of what it needs is in section 2 of the write-up: a bound on W along every spiral rho = u* e^{-c theta} from the arc
  |z| = s0 (c from the chain's to infinity, the last the real segment). The maximum principle on the transfer matrix fails (it
  contains the unordered pairs: fast growth e^75.4 against budgets e^47 to e^61); ordered pairs grow e^5 to e^20. Avoiding (M):
  the gap's own amplitude gives n0 = e^89.2 to e^90.9; F' to 0.00929296 plus the fast kernel (estimate) gives e^77.65 to e^77.95.
  So A, B, C beat D by 5.5, 11.4, 13.5 in ln n0 only through (M).
- Part 3: Lemma C is correct; the G5 split is correct (the integral and its bound are both in the log).
- Part 4: second implementation agrees on all four chains (n0 exactly, ln C7 within 3e-4, r_tot to 1e-14 against the author's logs).

## Commits (`git log 043ecffb8..HEAD`)

```
e5309c01 proof: B1_ustar_review, the gain of A, B, C over D stated in ln n0
d143f74c SOFTWARE.md: folder list after make_doc_index.py write
700c7aa6 proof: B1_ustar_review, an independent review of Theorem B(1) at a larger u*
a8cd8745 b1_ustar_rev: sample R_Phi's function over the old sector too
69c36f27 b1_ustar_rev: print C_E of the readings without the flow-record comparison
fa73be17 b1_ustar_rev: R_C, T_F and J_max checks, the data under B5(1)'s reference
c614eab7 b1_ustar_rev: (M) budget, the real-segment and hybrid readings of C_E
26ce552b b1_ustar_rev: second implementation of J1's r_tot, B7's n0 and C7, chain D's cells
```

## Commands (from solver/proof unless stated; `L=~/out366x`, `LG=D:$L/final_D,A:$L/final_A,B:$L/s2_B,C:$L/final_C`)

| command | exit | decisive line |
|---|---|---|
| `nice -n 10 python b1_ustar_rev.py --logs=$LG --json=...` | 0 | `ALL PASS`; 95 ok, 0 fail; `chain D B7 n0: mine e^78.1, record e^78.1`; `chain B B7 ln C7: mine 45.8188, record 45.8190` |
| `... --mutate=eps --logs=$LG` | 1 | `chain D B7 ln C7: mine 56.7903, record 56.8329` (7 FAIL lines) |
| `... --mutate=gap --logs=$LG` | 1 | `path points ... outside the union of the cells: 47` |
| `... --mutate=g5 --logs=$LG` | 1 | `chain D r_tot split at ln n 55.5 ...: mine 5161.9, record 0.95437` (15 FAIL lines) |
| `python wrap_prose.py --since 043ecffb8` (root) | 0 | `0 of 167 files gained prose lines over 120` |
| `python proof_status_lint.py` | 0 | `0 lines listed, 52 results` |
| `python check_links.py` | 0 | `1713 links checked, 0 broken` |
| `python make_doc_index.py write`, then `check` | 0, 0 | `wrote notes/README.md ... and SOFTWARE.md's folder list`; `check: pass` |
| `python check_la_sites.py` (solver/proof) | 0 | `2298 sites, 2298 exempt ... 0 left` (after replacing `**` and `math` calls by mpmath calls) |
| `python check_csv_makers.py` | 0 | `298 tracked CSVs: 244 named by a script`; I add no CSV |

Records and logs: `~/out366y/rev_unmutated.log`, `rev_unmutated.json`, `rev_mut_{eps,gap,g5}.log`. No run took over 5 s, so no
forecast file was needed. I did not rerun a chain. The script needs no 80-bit longdouble and no `hpkernel`.

## What is not done

- A certificate for (M). Only the reduction (spiral family), the budget numbers and the failure of the cheap proofs.
- Lemma 3's formula, Lemma Pi, the ball enclosures of the cells, J1's harmonic counts (2, 3, 10, 11), Lemma P's norm (taken from the `ift` record).
- The second implementation is mpmath at 40 digits, not interval arithmetic; it shares the stored records and the formulas of J1 4 to 6 and B_chain 8.3.
- I read B1_ustar.md before deriving Claim 1, Lemma C and the split, so those are not blind derivations.
- An exploratory double-precision run of the transfer matrix round the loop of R_out (chain B) lost all digits (growth e^80) and is not
  quoted or kept; the e^75.4 in the write-up is the exact fast-kernel factor, computed in the script.

## Wrong or loose in the notes (not fixed)

1. `b1_ustar_*_jscan.json` and the note's thresholds "split closes from" (D 55.5, A 56.0, B 57.5, C 60.0) use B5(1)'s amplitude
   339 088.7286 (Z = 0.0089, L0 = 79.55), not each chain's own b5x (D 407 576). Reproduced to 1e-12 only with that value. With the chain's own,
   A closes from 56.5 and B from 58.0. All below L0: n0 is unaffected.
2. `b5_flow.py` (the first F') cannot run above u* = r_p^2 sin(pi/4 - kappa) = 0.0090 (its `cover` test), so chains A to D have one rigorous F'
   (`b5_path_review.py`) and a double-precision cross-check; B1_ustar.md says "checked by the review's flow" correctly but 17.6's "second implementation"
   wording does not carry to these u*.
3. `b5_jump.py --cont`'s test `u* <= Zc <= cover` is trivial on a path record (both are the cells' rmax); the real check is `consts`'s refusal of a cell outside D.
4. J_max = 10 is hard coded in `b5_flow.py` and used (as 11) by `b5_path_review.py` without a check; the C-row Jacobian entry is at most 3.23.
5. B1_ustar.md §0 says (M) is "not proved" and §2 says the Groenwall bound along rays fails; true, but the reason for the failure of the cheap
   maximum-principle route (unordered pairs, e^75.4) and the explicit family that would prove it are in the review, not the note.

## Proposed findings row (status: conditional)

B1_ustar review (#366): Claim 1, Lemma C and the G5 split hold; chain D (u* = 0.00929296, n0 = e^78.5) is certified, conditional on J1_lemma 8's inputs. (M), Y+(u*) along gamma' and along the real segment, is not proved above B8's rho_max = 0.0093: chains A, B, C (e^73.0, e^67.10, e^65) are conditional on it; without it the best is about e^77.7. A second implementation agrees.

## Proposed issue comment

Review of #366's B1_ustar.md (proof/B1_ustar_review.md, solver/proof/b1_ustar_rev.py, branch wip/i366-ustar-review).
Chain D (u* = 0.00929296, n0 = e^78.5): certified, conditional on J1_lemma 8's inputs; Claim 1 holds (no B5(1) constant is used off the path), (M) is a fact there since B8's rho_max = 0.0093 >= u*.
Chains A, B, C (e^73.0, e^67.10, e^65): conditional on (M), which is not proved. Lemma C and the G5 split are correct. (M) needs a bound on W along every spiral rho = u* e^{-c theta} from the arc |z| = s0; the maximum principle on the transfer matrix fails (unordered pairs, e^75.4 against budgets e^47..e^61), and the (M)-free readings give e^77.7 to e^90, no gain over D.
A second implementation (mpmath, from the stored records) reproduces n0, C7 and r_tot of all four chains; controls eps, gap, g5 exit 1. One record inconsistency (jscan's x_B5), no effect on n0.
