# Report: the energy estimate for (HF), #361 P13 (branch wip/i361-mode-energy)

Start 2026-12-26 04:44 UTC, end about 05:20 UTC (clock, `date -u`).

## Verdict
t5's argument holds with four corrections, and (HF) is closed for C^infinity modes at every real D >= 10018/9, except the open items below. Status: *proved* by hand for the system, the commutator calculus, the level-k rate, the Lasota-Yorke step and max|c_x|; *certified* for max|c_x| <= 0.1075 (D >= 1113.11) and 0.05648 (D >= 2002); C_nl and so the number k1(D) are *numerical evidence* (the nodes' norms are certified at 190 nodes only). The note says: not reviewed.

Corrections to t5's steps:
1. Step 3: the scaling gives -(k+1), not -k (the equations carry +Pi). Rate: beta_k = (n+1)/2 - (k+1) + (k+1/2) max|c_x| + C_nl.
2. Step 3: in the (Pi, Psi) form the speed's derivative costs (k+1/2) m_x on the energy, not k m_x: k+1 from the commutators, -1/2 back from the integration by parts. In 1D flat this is the known 2k+1 on the squared norm.
3. Step 4: true for H (bounded at every level, constant (n-1)/((n+1)/2+k)). False for I (hE -> hc): the integral of s f(sx) diverges on low levels of L2(x^n dx) for n >= 3. The lower-order terms need a pointwise lemma (Lemma P) and k-1 > (n-3)/2. Not an extra condition at k1.
4. Step 2/5: the norm must hold every level up to k (top and L2 alone do not bound the lower-order terms).
Not sharp: k1 = 624 (D 1113.11), 1061 (D 2002) against 1004 of smooth; any k works.

## Commits (c1dbd2698..HEAD)
- 6edd3583f mode_energy_check: energy estimate checks for the one-period map (also data/mode_energy.csv)
- dd6964de0 proof: the energy estimate behind (HF), every D >= 1114 (proof/A_all_modes_energy.md, 173 lines; SOFTWARE.md index)
Patches: ~/outmodeenergy/patches/ (2).

## Commands (from solver/inner_conv unless noted)
- `mode_energy_check.py forms` exit 0 (7 ok): Pi=Y, Psi=exZ divergence form residual 0; energy integrand identity; [d,x d/dx]=d.
- `mode_energy_check.py closure --kmax=4` exit 0 (28 ok): a_{k,k-1} = +-k a', level-k coefficient (-1)^k (k+1) c_x, no pole at x=0.
- `mode_energy_check.py rate` exit 0: k=0 rate 2.0397 vs bound 2.0544; k=1 1.1035 vs 1.1633; all k <= 8 below the bound (n=5).
- `mode_energy_check.py number --csv=data/mode_energy.csv` exit 0: max|c_x| <= 0.10750 (D 1113.11), 0.05648 (D 2002).
- `mode_energy_check.py all --csv=data/mode_energy.csv` exit 0, 66 ok, 0 FAIL, 70 s; log ~/outmodeenergy/all.log.
- Mutations, all exit 1: forms --mutate=dim, forms --mutate=sign, closure --mutate=odd, rate --mutate=dim|sign|smallX|smallk, number --mutate=bigm.
- Root: wrap_prose.py --since c1dbd2698 (0), proof_status_lint.py (0), check_links.py (0), make_doc_index.py check (0, after write), check_csv_makers.py (0); solver/proof: check_la_sites.py (0).
- WebSearch: Nussbaum (Duke 37 (1970) 473-478) and Hennion (Proc. AMS 118 (1993) 627-634) verified by title and journal only.

## Not done
- (O1) density of even polynomials in F_k; (O2) C^k with parity in F_k; (O3) bounded inverse of 1 - H R1 on levels below k; (O4) Theorem A of smooth is stated for D >= 2002, its inputs hold on [1114, 2002) but were not rerun; (O5) closure checked symbolically for k <= 4, proved by hand for all k; (O6) no independent review, no second implementation; (O7) D = infinity, non-spherical modes, completeness, multiplicities.
- The nodes' norms (Y 12.9, Z 90.3, E 55.6) bound C_nl crudely; box-wide certified norms of Y, Z were not computed.
- `rate` is at n = 5 in the default run (n = 6 by hand, same pattern); packets reach the bound only for k <= 2, higher k are lower-order dominated at q = 32.
- MRRS and BCG were not reread; the note cites their device from LIT_REVIEW L25 (abstracts). Suggest reading before the note is relied on.

## Anything wrong in the notes
- smooth.md Theorem S: k_S(D) = 1004 is for its (HF)(iii) rate; the energy estimate gives only an upper k1, and the proof route needs "some k". Not an error, but k_S is not attained.
- smooth.md section 4 says (HF)(ii) needs the weight x^n: confirmed; and "the constraint operators H, I, which are bounded and smoothing": I is not bounded on low levels (see correction 3).
- smooth.md Theorem A is stated for D >= 2002 while box.md counts from 1114.

## Proposed sentence changes (not made)
- smooth.md verdict, Fails 2 bullet: append "The energy estimate is done in [A_all_modes_energy.md](A_all_modes_energy.md): (HF) holds for C^infinity modes at every real D >= 1114, with the open items listed there (*proved* modulo those)."
- smooth.md Theorem S: add "Theorem E of A_all_modes_energy.md replaces the hypothesis (HF) by its items O1 to O4 for every k >= k1(D) (624 at D = 1113.11, 1061 at D = 2002, *numerical evidence* for the constant C0); the threshold k_S is not needed."
- box.md line 15-17: "Modes that are only C^k ... are covered by Theorem E of [A_all_modes_energy.md](A_all_modes_energy.md) for k >= k1(D), conditional on its open items O1 to O4 (*conditional*)."
- PROOF_QUEUE.md P13 "Open:" list: replace "modes that are smooth but not analytic at the center" by "C^infinity modes: energy estimate in A_all_modes_energy.md, open items O1 to O4 and a review".

## Proposed findings row (<= 400 chars)
`2026-12-26,choptuik-sprite2,"…/wmodeenergy",friction,"(HF) of A_all_modes_smooth: level-k energy estimate in (Pi, Psi) form gives rate (n+1)/2-(k+1)+(k+1/2)max|c_x|, max|c_x|<=0.1075 for D>=1114 (certified from sup|c| by Schwarz-Pick); C^infinity modes are analytic modulo O1-O4 (*proved* modulo; constant C_nl *numerical evidence*, unreviewed)"`

## Proposed issue comment
Closed the energy estimate for (HF) in proof/A_all_modes_energy.md (branch wip/i361-mode-energy). The (Pi, Psi) system in N = n+1 dimensions is symmetric hyperbolic with no singular term; commutators close exactly (Lemma 1, checked for k <= 4 at symbolic n); the level-k rate is (n+1)/2 - (k+1) + (k+1/2) max|c_x| + C_nl with a good flux at X; max|c_x| <= 0.1075 for every D >= 1114 (python-flint, from sup|c| by Schwarz-Pick). Corrections to t5's steps: -(k+1) not -k; (k+1/2) m_x; I is not bounded on low levels; the norm needs all levels. Any k >= k1(D) works (624 at D 1113.11, 1061 at D 2002; the sharp 1004 is not needed). Open: O1 to O4 and an independent review; the method is that of MRRS and BCG, not reread.
