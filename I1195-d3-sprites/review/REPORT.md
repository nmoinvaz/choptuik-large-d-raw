# REPORT: independent review of notes/LOW_D_AT_3.md (#1195, #1328)

Branch `wip/i1195-d3-review` from 1d1683366. Note: `notes/LOW_D_AT_3_review.md` (150 lines). Script: `solver/rt/rt_d3_review.py`.
Started 05:58 UTC, finished 06:16 UTC on the sprite clock (`date -u`).

## Verdict

| link of the note | verdict |
|---|---|
| the W row is homogeneous in W at eps = 0 (R1t = 4 W (s3 - s2)) | **holds** (checked symbolically, no difference from the note) |
| a regular centre gives W = 0 on the whole half line | **holds with a change**: proved with xi W = A(t) H, needs only W = o(1/xi) and s2 - s3 integrable; no series, no analyticity |
| the light cone then needs c = 0 | **holds** |
| c <= -0.034 along the walk, and falling | **holds with a change**: max c_max = -0.03405 (eps 0.00262); c_max is not monotone, c_min falls |
| so there is no root with W not zero at eps = 0 that continues the branch | **fails as worded**: it excludes a regular, bounded limit only. The branch has W(1) >= 0.17, so its limit is not that; a centre layer with a singular outer solution is not excluded; the plain D = 3 system is not excluded (no root found) |
| the branch turns at eps about 0.003 | **fails**: nine newer solves down to eps 0.002559 (Delta 2.3175) still rise; all 12 windows tried are refuted |

The one sentence the note may keep for section 1 (status words of AGENTS.md): "At eps = 0 the W row integrates to xi W = A(t) H,
H = mu + Q xi^2, so a solution with W = o(1/xi) at the centre has W = 0 (proved); a singular W = a/xi is the homogeneous solution
and the W row does not exclude it. A root of the plain D = 3 system (W = 0, c = 0) is neither found nor excluded."

## Branch's commits (patches in ~/out1195rev/patches/)

```
142fa8683 rt_d3_review: derive the W rows and cone; test fold windows
8d71367e5 rt_d3_review: the log growth the identity asks for, D matching
3e9e38992 notes: LOW_D_AT_3_review, a second derivation and the verdict per link
9b5f8cc20 notes: index the LOW_D_AT_3 review      (make_doc_index.py write: notes/README.md, SOFTWARE.md)
```

## Commands (from the worktree root; `( ulimit -v 4500000; nice -n 10 ~/venv/bin/python ... )`, logs `~/out1195rev/final_*.log`)

| command | exit | decisive line |
|---|---|---|
| `rt_d3_review.py derive` | 0 | "all checks passed" (24 ok lines: R1t equals the note's, homogeneous at eps = 0, T2-T4 equal, cone equal, identity s2-s3 = 2 mu H_x/H, balance a^2 = 8 mu^2) |
| `derive --mutate=wsign` | 1 | "difference -8*W*s3" in the R1t match |
| `derive --mutate=w2` | 1 | "derived T2 equals the note's: difference -W**2*xi/(2*mu)" |
| `derive --mutate=hcone` | 1 | cone "difference -2*W*eps*(m - 2*mu + p)" |
| `derive --mutate=hdef` | 1 | "s2 - s3 = 2 mu H_x / H" FAIL |
| `derive --mutate=sing` | 1 | "forces a^2 = 4 mu^2" FAIL |
| `rt_d3_review.py numbers` | 0 | c_max max -0.034052 at eps 0.00262; all 12 windows REFUTED; Delta monotone through the 9 new rows |
| `numbers --mutate=shift` | 1 | agreement with the walk's rows fails |
| `numbers --mutate=win` | 1 | control of the criterion fails |
| `wrap_prose.py --since 1d1683366` | 0 | 0 of 200 files gained prose lines over 120 |
| `proof_status_lint.py` | 0 | 52 results in the reference |
| `check_links.py` | 0 | 1847 links checked, 0 broken |
| `make_doc_index.py check` | 0 | check: pass |
| `solver/proof/check_la_sites.py` | 0 | 0 left, 0 stale exemptions |
| `check_csv_makers.py` | 0 | no CSV added by this branch |

The script needs no 80-bit `np.longdouble` (numpy float64 and sympy only). Each run was capped at 4.5 GB of address space (ulimit -v), 3 processes at most; memory use was not measured.
The controls were first run (and `hdef` fixed once: its first version mutated the definition together with the test, so it
passed with exit 0 when it must fail; it now mutates only the tested H).

## What was done, and what it rests on

- **Shared with the note:** `rt_horizon.Omegas` (EEG's Eq. (5), checked against the covariant equations by `rt_eqs_check.py`) and
  `rt_d3_fit.fold_fit` (the note's fold law, used because the task asks to test the note's windows). Nothing else; I did not read
  `rt_shoot_weqs_check.py`. The older `rt_shoot_eqs_check.py` was read for the definition of s_i, d_i.
- **Not independent of the physics:** the cone needs omega_2^+ to be C^1 at xi = 1 (as the solver assumes). The identity
  s2 - s3 = 2 mu H_x / H follows from the definitions of EEG's Eq. (4), so it holds for fields from a metric; the solver's states
  satisfy the constraint only to its residual.
- **Hand work (proved by hand, with sympy checks of each identity it uses):** xi W = A H, the regularity condition, the exact
  (xi W/H)' = eps G / H. **Formal:** the leading balance with W, s_i ~ 1/xi (a^2 = 8 mu^2, s2 = s3 = -2 mu/xi, s4 = o(1/xi)); its
  existence as a solution is a conjecture, only the leading order is checked.

## Not done

- No state-level check: the .rts files of the walk are not in the repository or on the sprite, so the integral of s2 - s3 and
  H1 were not computed on fields; H1 comes from W1/(2 eps) + mu (a few percent).
- No layered-limit solve and no root search of the plain D = 3 system (the task did not ask; the first needs a solver build, which
  is barred here).
- The note's walk rows below eps 0.003 were not re-solved; the new solves are the coordinator's, taken from the task message
  (D - 3 for four rows is given to 5 digits, matched to the walk's rows at 2e-5 relative).

## Anything wrong in the notes (reported, not fixed)

1. LOW_D_AT_3.md verdict: "the system at eps = 0 has no root with W not zero" and section 1's "so W = 0 everywhere" omit the
   hypothesis (regular centre, W = o(1/xi)); the headline overstates it (section 3 of the review).
2. "So the branch seems to turn at eps_s about 0.003": refuted by solves to eps 0.002559.
3. "Rows below eps 0.003 ... are not resolved": at eps 0.002684, 0.002642, 0.002624 the 192-point Delta differs from the M = 128 row by
   1.1e-10, 2.5e-10, 2.7e-10. The label describes the constraint, not Delta at this level.
4. "c <= -0.034 along the computed walk and falling" (section 5): c_max is -0.0459 at eps 0.00347 and -0.0341 at 0.00262.
5. Small mismatch on rerun: the note's fit of the 13 rows eps 0.0047-0.0097 gives e_s 0.0030 (0.0027-0.0032); the same code and window
   give 0.00294 (0.00264-0.00320); for mu the note has 0.0028 (0.0026-0.0031), the rerun 0.00280 (0.00252-0.00304). I do not know
   the note's exact row selection.
6. "The limit is singular at the centre" (verdict bullet 3) is stated as a fact; the data show the first node's |W|/xi at 0.32 to 0.35
   at xi = 0.02 (the regular form W = W1 xi) for eps <= 0.005. What grows is d3 and the series' radius shrinks: a centre layer, not
   yet shown to be singular in W.

## Text changes for LOW_D_AT_3.md (the note is not edited here)

1. Verdict bullet 1: replace "the system at eps = 0 has no root with W not zero" by "the system at eps = 0 has no root with W not zero and
   a regular centre (W = o(1/xi), s2 - s3 integrable): there W = 0 and the cone needs c = 0. Roots with a singular centre or a centre
   layer, and a root of the plain D = 3 system (W = 0, c = 0), are not excluded".
2. Section 1, "Centre": add "at eps = 0 the row integrates to xi W = A(t) H, H = mu + Q xi^2 (s2 - s3 = 2 mu H_x/H); A = 0 for a regular centre.
   W = a/xi is the homogeneous solution and the row does not exclude it" and keep W1 = 0 as its first coefficient.
3. Verdict bullet 2 and section 3: delete "So the branch seems to turn at eps_s about 0.003" and the fit's eps_s values; insert the sentence
   in the review's section 5 ("Delta rises to 2.3175 at eps 0.002559 ... not decided"). Qualify "not resolved" for Delta (item 3 above).
4. Section 5: replace "c <= -0.034 along the walk and falling" by "c_max <= -0.0341 on the 31 profile rows, not monotone (-0.0459 at eps 0.0035,
   -0.0341 at 0.0026); c_min falls monotonically from eps 0.04".
5. Verdict bullet 3: replace "The limit is singular at the centre" by "the fields grow in a centre layer": max|d3(t, 0)| goes as eps^-0.38 and the
   series radius is about 0.06, while |W|/xi at xi = 0.02 stays 0.32-0.35. Add the identity int_0^1 (s2 - s3) dxi = 2 mu ln(H1/mu), which grows like
   2 mu ln(1/eps) while W(1) is fixed (about 0.6 at eps 0.059, about 1.5 at 0.0026; from the profile table).
6. Section 6: "A centre layer of width about eps^0.3 would remove the series trouble" is a reading, not a result; add that the leading balance
   at the centre with W = a/xi gives a^2 = 8 mu^2 and s2 = s3 = -2 mu/xi (formal, `rt_d3_review.py derive`).

## Proposed findings row (398 characters; status: proved by hand / checked symbolically / numerical evidence)

#1195/#1328 review of LOW_D_AT_3: at eps = 0 the W row is homogeneous, so W = o(1/xi) at a regular centre gives W = 0 (proved by hand; rows checked symbolically). That excludes regular roots only, not a centre layer or a root of the plain D = 3 system. Nine newer solves (to eps 0.002559, Delta 2.3175, still rising) refute all 12 turning-point windows (numerical evidence). Delta(3) not estimated.

## Proposed issue comment

Independent review of notes/LOW_D_AT_3.md (branch `wip/i1195-d3-review`, notes/LOW_D_AT_3_review.md, solver/rt/rt_d3_review.py).

- The equations hold. I derived the W, s_i, d_i rows and the cone from EEG's Eq. (5) myself (checked symbolically, 24 checks, 5 mutation controls exit 1). They equal the note's term by term. At eps = 0 the W row is homogeneous: R1t = 4 W (s3 - s2).
- The centre argument holds for regular centres and is simpler than the note's: at eps = 0, xi W = A(t) H with H = mu + Q xi^2, so W = o(1/xi) at the centre gives W = 0 (proved by hand). A singular W = a/xi is the homogeneous solution; the row does not exclude it.
- "No root continues the branch" does not follow. W(1) >= 0.17 on every row, so the branch's limit is not a regular root; a centre layer with an outer solution W ~ a/xi is not excluded (formal leading balance: a^2 = 8 mu^2, s2 = s3 = -2 mu/xi). A root of the plain D = 3 system (W = 0, c = 0) is not found and not excluded.
- Turning point refuted: nine newer solves reach eps 0.002559 (D - 3 = 6.55e-6), Delta 2.3175, still rising with dDelta/deps from -140 (eps 0.00302) to -536 (0.00257). All 12 windows of the note's square-root fit are refuted (numerical evidence). Delta(3) is not estimated.
- Smaller points: c_max is not monotone (-0.0459 at eps 0.0035, -0.0341 at 0.0026); the 192-point Delta agrees with the M = 128 rows below eps 0.003 to 3e-10.
