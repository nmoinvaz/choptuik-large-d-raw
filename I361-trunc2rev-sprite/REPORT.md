# REPORT: independent review of Theorem T' (#361, P6), t5's task

Start 2026-12-24 20:57 UTC (`start.txt`). Branch `wip/i361-truncation2-review` of the worktree `~/w361trunc2rev`, from 5048c72ce.

## Verdict

**Theorem T' stands from M = 135 on.** No wrong bound. Every changed lemma (E', V', R', N', Omega', D') was rederived by me before
reading sections 2 to 4 of the note and agrees (the note's a_c is sharper than mine by one factor of C^, and right). My own code
gives the note's Z_M, R_M, r_M at M = 135, 137, 201 to 8, 12 and 7 digits. Nothing fails, so there is no M above 135 from which "the rest"
stands: all odd M >= 135 stand.

Findings (ranked): wrong bound 0; gap in the argument 1 (text of Lemma E', the proof covers it); wording 3.

1. wording: section 7 of the note ("135 is the method's value", "103 is the floor", "about 125 the most one more change would give").
   With the same lemmas and m0 below the log's M2 the least odd M is 123 (float64, my own formulas; Z_M = 0.9386, D' binds). Three more
   short changes give about 113 by my estimate (not proved, not written out).
2. gap in the text: Lemma E' says the sources are below C(t)g(t) coefficientwise; Lemma D' uses delta-E-hat(t) <= delta-E-hat(rho),
   which is pointwise on [0, rho]. The proof of E' needs only the pointwise statement.
3. wording: "a lowering is caught because the ball verdict disagrees" is true for a mutation made in one of the two codes. Four mutations
   made in both (A: y + tau -> y; B: drop y1*tau; C: Lemma D' at m0 + 4, a hole at harmonic 103; D: D_0 halved) leave `trunc_bound2.py`
   and `trunc_check2.py` at exit 0 (M0' 135, 131, 135, 135). My check on the mutated CSVs exits 1 for each.
4. wording / provenance: the log's `nk_point.py` 2e56cf44b967 and `nk_cert.py` 710f8e20c944 are in no commit of the repository
   (34 commits of nk_point.py scanned, with and without CRLF). The current `nk_point.py` at the log's arguments (rerun, 501 s) closes with R 5.14e-16 and |X'A| 5.95e4 as logged and every class
   of Z at most the logged one (0.5199 against 0.5203, 0.4996 against 0.5000, ...), so the note's condition for a rerun holds; the note should say it.

Smaller: `trunc_norms2.py` writes `float(arb.abs_upper())` (can be one unit low, 1e-16); the "same zero" test at M = 199, 259 is necessary only
(the run's center in (Y, omega) is not stored).

## The branch

Commits after 5048c72ce (patches in `~/out361trunc2rev/patches/`):

    bda8e9c9f proof: A_all_truncation2_review.md, run time
    82e9e7b3a proof: A_all_truncation2_review.md, the rerun of nk_point.py
    166b812e0 trunc_review2_check.py: docstring
    40655dcba trunc_review2_check.py: a case where the propagator of Lemma D' is needed
    05e6f52c9 SOFTWARE.md: folder list of make_doc_index.py
    1f4525578 proof: A_all_truncation2_review.md wrapped
    3144cd818 proof: A_all_truncation2_review.md, draft
    bda341b07 trunc_review2_check.py: per-case ratios and small-Y cases of Lemma D'
    65b2846ec trunc_review2_check.py: --csv= reads another bounds file
    b1196d31b trunc_review2_check.py: no division by zero under noac
    e785c787a trunc_review2_check.py: an independent check of Theorem T'

## Commands and results

Every command: exit code and decisive line. Logs in `~/out361trunc2rev/` (`author_*.log`, `my_check_full.log`, `rerun_nk_point.log`).

My check (`solver/inner_conv/trunc_review2_check.py`; `--center=~/in361/inf130.json --log=~/in361/inf130.log`):

    trunc_review2_check.py                                  exit 0, 8 s; 10 checks N I E V N' D K Z U H, all ok
    --only=N --mutate=k0         exit 1  (y1 file 8.4548 against mine 10.5732)
    --only=E --mutate=intk       exit 1  (|c| 1.822 above C^ 1.350)
    --only=V --mutate=noac       exit 1  (|c - c_M| / a_c infinite)
    --only=N' --mutate=noshift   exit 1  (planted Y = 0: |w(t)| 0.146 against Theta' 0)
    --only=D --mutate=nopropD    exit 1  (delta c / D_0 3.77)
    --only=K --mutate=hole       exit 1  (column (0, 103) in no class)
    --only=Z --mutate=dropy      exit 1  (Z_135 0.8957 against 0.9045)
    --only=Z --mutate=halfZ      exit 1  (Z_135 0.6859)
    --only=U --mutate=cutshift   exit 1  (M = 199 does not meet)
    --only=Z --csv=/tmp/both_{A_dropy,B_noy1,C_hole,D_halfD0}.csv     exit 1 each (the four mutations in both codes, `both/`)

The author's programs (from `solver/inner_conv`, inputs `~/in361`, outputs in `~/out361trunc2rev`):

    trunc_norms2.py CENTER OUT --old=data/trunc_norms.json --actual=0.3,0.425,0      exit 0, 11 s; the table of sigma bit for bit as data/trunc_norms2.json
    trunc_norms2.py ... --mutate=unweighted|k0|noerr                                  exit 1 each
    trunc_bound2.py LOG NORMS NORMS2 OUT --cut=data/trunc_cut.csv                    exit 0; M0' = 135; csv bit for bit; M = 199, 259 meet
    trunc_bound2.py ... --mutate=XA|noprop|notail|halfint|oldexp|twoC|noshift|cutshift|ballfake|nodouble   exit 1 each (author_mut.txt)
    trunc_bound2.py ... --whatif=100                                                  exit 0; M0' = 125
    trunc_check2.py                                                                   exit 0; --mutate=halfint|intk|nosource|nopropD|colshift exit 1 each
    trunc_check2.py --center=CENTER                                                   exit 0 (66 s); --mutate=tiny exit 1
    nk_point.py CENTER inf 60 31 --Jc=130 --Mc=71 --M2=101 --goal=1e-20 --rho=41/1024  exit 0, 501 s; CLOSES, Z 0.5199, R 5.14e-16

The four mutations made in both codes (`both/A_dropy`, `B_noy1`, `C_hole`, `D_halfD0`, edited copies of `trunc_bound.py`, `trunc_bound2.py`):
`trunc_bound2.py` exit 0 each (M0' 135, 131, 135, 135), `trunc_check2.py` unchanged (exit 0).

Lints (from the root; the last from `solver/proof`): `wrap_prose.py --since 5048c72ce` 0, `proof_status_lint.py` 0, `check_links.py` 0,
`make_doc_index.py check` 0 (after `make_doc_index.py write`, which changed SOFTWARE.md's folder count), `check_la_sites.py` 0, `check_csv_makers.py` 0.
The sha256 of `~/in361/inf130.log` and `inf130.json` equal those of the raw-data repository (cc5dcaee..., b8c874d4...).

For t5: copy `rerun_nk_point.log` into the raw-data repository (a folder for this task) if the note is to cite it.

## What is not done

- Lemma C and the proof of convergence (section 7.3 of T, "goes through with Theta'") were read, not rederived with the integral norm.
- My Z_M verdict is float64 with the factor 1 + 1e-9, not balls. The author's ball verdict was read and run, not rewritten.
- The sufficient test that x_M of T' is the zero of the single runs at M = 199, 259 needs the run's center; not stored.
- "How low": 123 is a float64 scan (`--only=H`), not a ball verdict; 113 is an estimate. I did not write either change out.
- Single runs of 9.2 of T not run or checked.

## Anything wrong in the notes

See findings 1 to 4 and the "Smaller" line. Numbers of the note that I recomputed and found as printed are listed in section 6 of the review.

## Proposed findings row (<= 400 characters)

P6, Theorem T' (every odd M >= 135 has one real zero of F_M within 1.08e-14 of the center): independent review, T' stands; own norms and Z_M, R_M, r_M agree to 8, 12, 7 digits; 123 reachable with the same lemmas (float64); *certified* as the note, review in proof/A_all_truncation2_review.md. Findings: 1 gap in the text, 3 wordings, no wrong bound.

## Proposed issue comment

Review of A_all_truncation2.md (Theorem T', M >= 135): **T' stands.** I rederived Lemmas E', V', R', N', Omega', D' before reading them and found no wrong bound. My own code (exact integers, python-flint, then float64) gives the norms <E>, <Y> at sigma 0, 0.3, 0.425 to 16 digits (0.425: 9, the file counts the fixed-point rounding) and Z_M, R_M, r_M to 8, 12, 7 digits at M 135, 137, 201. The class boundary m0 = M2 = 101 is covered (no column in no class); the shift of N' is needed (planted instance Y = 0). The current nk_point.py rerun at the log's arguments reproduces R and X'A and every Z class at most the logged one.

Findings: (1) wording: 135 is not the method's value, with m0 below M2 the least M is 123 (float64), about 113 with three more short changes (estimate). (2) gap in the text: Lemma E' says coefficientwise, D' uses it pointwise on [0, rho]. (3) wording: four mutations made in both codes of trunc_bound2.py pass unseen (exit 0); my check catches all four. (4) provenance: the log's nk_point.py/nk_cert.py hashes are in no commit; the rerun closes it.

Review: proof/A_all_truncation2_review.md; check: solver/inner_conv/trunc_review2_check.py (10 s, nine planted faults exit 1).

## Forecast scored

See `forecast.md`, last section: verdict right; no error where forecast; norms and bounds agree better than forecast; 'how low' right in number, wrong in reason.
