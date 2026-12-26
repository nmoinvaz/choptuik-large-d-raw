# REPORT: independent review of three changes to the all-harmonics box program (#361, P10 and P12)

Written by the reviewer agent on the sprite, branch `wip/i361-box-code-review` (from 7d357b604). Start 2026-12-26 15:39 UTC, end 16:52 (the cap was 6 hours).
FIRST.md (parts A and B, written 15:57, updated 16:35) is `~/outcurvrev/FIRST.md`; patches are in `~/outcurvrev/patches/`; the raw logs and forecast are in `~/outcurvrev/raw/I361-box-code-review-sprite/` and `~/outcurvrev/forecast.md`.

## Verdict

**The 27 runs may go on: yes.** I found no wrong bound in the rows left out, the moduli in real numbers, the smaller bound of the second
derivative or the join with it. Six findings, none of them a wrong bound:

| # | rank | where | what | cost to repair |
|---|---|---|---|---|
| 1 | gap in the argument | `nk_box.py poly`, A_all.md Lemma 2 | the columns mu < 0 are taken equal to those mu > 0, which needs X'(e) to commute with the reflection to the bit; `np.tensordot` forms its coefficients and no line checks it. On this OpenBLAS 0 of 3.4e7 entries differ (random symmetric inputs); another BLAS may differ in a last bit, at most 7e-3 in Z (twice |X'| u (2 + Op)) against a margin of 0.03 | run `box_code_review.py xsym DIR 90 41` after `poly` (new script, nothing hashed) |
| 2 | gap in the argument | A_all.md section 4, "Second derivative" | the two-line proof says every field is a sum of products; E and c are not (implicit solution, exponential), and the norms must be those of multilinear maps with a separate argument per slot. The claim is true: proof in the note, point 4 | wording, 4 lines (diff below) |
| 3 | gap in the argument | `nk_box_join_curv.py` | `--source=FILE` is taken as is (only its sha256 is printed), and `nk_cert.py` (U = 2^-53 of every gamma) and `conv.py` are not in the samples' tag | 5 lines in the wrapper, which is not hashed (diff below) |
| 4 | wording | `c0550ab92`, `40933f462`, `nk_point_rows_check.py` | "every bit" is false for one entry of `weighted`, the w column, by one ulp (numpy's gemv rounds differently in real and in complex numbers); `nk_point_rows_check.py --old=b58842676` exits 1 at D = inf, J 14, M 9 (moduli_random 2e-16), 0 at e = 1/10000. No bound uses that entry. "Only B lowers a power" is half of the proof of the zero rows | docstring |
| 5 | wording | A_all_second_box.md section 7 | the row for `nk_box_join_curv.py` "on a box planted from the numbers of section 5" has no committed planting script (mine, `plant`, gives the same 1.317e13 and 1.962e12, 0.991) | add one |
| 6 | wording | A_all.md sections 3 and 4, commit message of `1dde7ce1c` | C_note 1.001e12 (section 3) is below S'' 1.82e12 (section 4): the note's majorant keeps the variables (Y, w) apart and takes the largest class, the program's S(t, t) sums them (8.0e11 for the largest class here, 2.3 times below); both are bounds. "7 to 15 times below Cauchy's" is 6.5 to 6.7 at the second solution | wording, or use the largest class: C 2.3 times smaller, not needed |

C is not binding at Z = 0.94: the join needs (1 - Z)^2 > 2 C R, so C could be 8 times larger. The new bound matters only because Cauchy's
1.3e13 leaves Z <= 0.945.

## Diffs (proposed, nothing applied)

Finding 3, `solver/inner_conv/nk_box_join_curv.py`, after `text = text.replace(b"\r\n", b"\n")`:

```diff
+assert not source or hashlib.sha256(text).hexdigest() == "a17507fca38755d620e76ffad189a7077d0854e6b95e96a7cf5263cdac2da29f", "--source is not 1dde7ce1c's nk_point.py"
+for name in ("nk_box.py", "nk_point.py", "nk_fixed.py", "nk_cert.py"):
+    blob = subprocess.run(["git", "show", f"1b30b671c:solver/inner_conv/{name}"], cwd=HERE, check=True, capture_output=True).stdout
+    assert open(os.path.join(HERE, name), "rb").read().replace(b"\r\n", b"\n") == blob, f"{name} is not the samples' commit's"
```

(The sha256 is that of `git show 1dde7ce1c:solver/inner_conv/nk_point.py`. The four files of this branch are those of `1b30b671c`.)

Finding 1, after `nk_box.py poly` and before the samples, from `solver/inner_conv`: `python3 box_code_review.py xsym $DIR 90 41`
(exit 0). It reads `X.npy` and each `X<k>.npy`; `--mutate=asym` and a planted ulp exit 1. If it ever fails, add
2 |X'| u (2 + Op), about 7e-3, to Z, or form `X.npy` with an explicit symmetrization after `tensordot`.

Finding 2, A_all.md section 4, after "Every field is a sum of products of its arguments":

```diff
+E and c are not, but their parts of degree k are: E_k is the sum of the powers L^n of the linearization (norm at most q < 1)
+applied to a sum of products of lower parts, and c = c_0 exp(I dE). The parts are multilinear maps with a separate argument in
+each slot, and it is their norms that add up to s_k.
```

## The branch

Commits on `wip/i361-box-code-review` (patches in `~/outcurvrev/patches/`):

- `814ed305b` proof: review of the changes behind the second solution's box runs
- `8adfbd981` box_code_review: checks of the changes behind the box runs

## Commands, exit codes, decisive lines

All from `solver/inner_conv`, under `nice -n 10`, with `ulimit -v 3000000` (4500000 for the whole selftest). Logs are in
`~/outcurvrev/raw/I361-box-code-review-sprite/`. `box_code_review.py selftest CENTRE WORKDIR`
ran all of the following as processes, with the exit code each must give:

| check | exit | wanted | decisive line |
|---|---|---|---|
| A.1 rows, e = 0 | 0 | 0 | PASS: 0 arrays have a nonzero row below j0 - 1 |
| A.1 rows, e = 1e-4 | 0 | 0 | PASS: 0 arrays have a nonzero row below j0 - 1 |
| A.1 rows, --cut=9 --chain=1 | 0 | 0 | PASS: 0 arrays have a nonzero row below j0 - 1 |
| A.1 rows, --mutate=low | 1 | 1 | FAIL: 18 arrays have a nonzero row below j0 - 1 |
| A.3 compare, D = inf | 0 | 0 | PASS |
| A.3 compare, D = 10002 | 0 | 0 | PASS |
| A.3 compare, --mutate=ulp | 1 | 1 | FAIL |
| A.3 compare, D = inf, J 14, M 9 (the w column: 1 ulp) | 0 | 0 | PASS |
| A nk_point_rows_check --old, D = inf, J 14, M 9: its finding | 1 | 1 | FAIL |
| A.2 moduli, 80 bits | 0 | 0 | PASS |
| A.2 moduli, --mutate=round | 1 | 1 | FAIL |
| A nk_point_rows_check, D = inf | 0 | 0 | PASS |
| A nk_point_rows_check, --old | 0 | 0 | PASS |
| A nk_point_rows_check, --mutate=low | 1 | 1 | FAIL |
| B.5 series | 0 | 0 | PASS |
| B.5 series, --mutate=series | 1 | 1 | FAIL |
| B.5 series, --mutate=slope | 1 | 1 | FAIL |
| B.6 diffs | 0 | 0 | PASS: the largest second difference is 0.0138 of the bound |
| B.6 diffs, --mutate=low | 1 | 1 | FAIL: the largest second difference is 13.8480 of the bound |
| B.6 diffs, --mutate=class | 1 | 1 | FAIL: the largest second difference is 0.0138 of the bound |
| B.6 diffs, positive fields | 0 | 0 | PASS: the largest second difference is 0.0696 of the bound |
| C.7 syntax trees, 1b30b671c and 1dde7ce1c | 0 | 0 | PASS |
| C.7 syntax trees, b58842676 and 1dde7ce1c | 1 | 1 | FAIL |
| C.9 reflection of X' (tensordot), n + 1 = 1933 | 0 | 0 | PASS |
| C.9 reflection, --mutate=asym | 1 | 1 | FAIL |
| C.8 planted box, fault None: plant | 0 | 0 | planted 27 samples in /home/sprite/outcurvrev/work/bcr/box_plain, tag 89f9449b30f9470e, fault None |
| C.8 planted box, fault None: nk_box_join_curv | 0 | 0 | == Cauchy's C 1.317e+13: CLOSES; 1dde7ce1c's C 1.962e+12: CLOSES |
| C.8 planted box, fault z: plant | 0 | 0 | planted 27 samples in /home/sprite/outcurvrev/work/bcr/box_z, tag 89f9449b30f9470e, fault z |
| C.8 planted box, fault z: nk_box_join_curv | 1 | 1 | == Cauchy's C 1.317e+13: DOES NOT CLOSE; 1dde7ce1c's C 1.962e+12: DOES NOT CLOSE |
| C.8 planted box, fault C: plant | 0 | 0 | planted 27 samples in /home/sprite/outcurvrev/work/bcr/box_C, tag 89f9449b30f9470e, fault C |
| C.8 planted box, fault C: nk_box_join_curv | 1 | 1 | == Cauchy's C inf: DOES NOT CLOSE; 1dde7ce1c's C inf: DOES NOT CLOSE |
| C.8 planted box, fault tag: plant | 0 | 0 | planted 27 samples in /home/sprite/outcurvrev/work/bcr/box_tag, tag 89f9449b30f9470e, fault tag |
| C.8 planted box, fault tag: nk_box_join_curv | 1 | 1 | == Cauchy's C nan: DOES NOT CLOSE; 1dde7ce1c's C nan: DOES NOT CLOSE |
| C.8 planted box, fault None --mutate=curv: plant | 0 | 0 | planted 27 samples in /home/sprite/outcurvrev/work/bcr/box_plain, tag 89f9449b30f9470e, fault None |
| C.8 planted box, fault None --mutate=curv: nk_box_join_curv | 1 | 1 | == Cauchy's C 1.317e+13: CLOSES; 1dde7ce1c's C 9.808e+11: CLOSES |
| C.9 xsym on a symmetric X.npy | 0 | 0 | PASS |
| C.9 xsym with one entry changed by an ulp | 1 | 1 | FAIL |

Final line of the log: PASS

Also run by hand (all exit as wanted):

| command | exit | decisive line |
|---|---|---|
| `nk_point_errv_check.py c_20002.json 6 5 --Jc=30 --Mc=23 --M2=9 --dN=40 --dL=30 --N1=12 --Lm=11 --rho=1/36 --chunk=2` | 0 | PASS: true error 3.45e-4 of gamma times weighted |
| the same with `--mutate=tight` | 1 | FAIL: 3.45 |
| `nk_box_xsum_check.py --xsum=small` | 0 | PASS: error 3.28e-06, bound 2.29e-05 |
| the same with `--mutate=tight` | 1 | FAIL: bound 2.29e-07 |
| `nk_point_rows_check.py c_10002.json 14 9 ... --old=b58842676` | 0 | every bit equal; V 12.58 s, now 0.93 s (-93 %) |
| the same on `centre_36_m131.json` (D = inf) | 1 | DIFFERENT: moduli_random (2e-16): the w column |
| `box_code_review.py diffs ... --n=6 --scanj=2 --scanm=5 --r=1e-16,0.05,0.2 --e=0,1e-4` | 0 | PASS: largest second difference 0.0138 of the bound (72 times at e = 0, 74.5 at 1e-4, 180 and 218 at 0.2) |

c_10002.json is `centre_36_m131.json` with "D": "10002" (a copy; the inputs were not changed).

Lints from the root of the worktree after the last commit, each exit 0: `wrap_prose.py --since 7d357b604` (0 files gained prose lines over 120),
`proof_status_lint.py`, `check_links.py` (2469 links, 0 broken), `make_doc_index.py check` (pass; `write` run, nothing left to commit), `check_csv_makers.py`
(no CSV added), and `check_la_sites.py` in `solver/proof`. The note is 130 lines. `box_code_review.py` needs an 80-bit `np.longdouble` only for
`moduli`; `selftest` skips those two checks on a machine without it, and `moduli` stops with a message.

## What is not done

- `nk_curvature_check.py` of 1dde7ce1c: it needs `u_13_90_200.npz` of raw folder I89-low-dh370, which is not on this machine.
- No run of `nk_point.py` at D = 20002 (5.5 GB, 5934 s) and no real sample; the planted box carries the note's numbers and my norms,
  not the program's.
- The real X'(e) is not at hand: `reflect` is on random symmetric matrices of the real size (n + 1 = 1933 and 2003; the real one is 3823).
- The ellipse bounds B (`nk_box.py ellipse`) and the nodes' rounding to 2^-30 are the method's and were not reviewed.
- `nk_box.py margin` is replaced in the note by the assertion in `State.__init__` (line 81); I read it and did not test it.
- Controls `--mutate=center` and `--mutate=inverse0` of the box (the note says not yet run) are not done: they need real samples.

## Anything wrong in the notes

- A_all_second_box.md section 7, row for `nk_box_join_curv.py`: no planting script in the repository (finding 5).
- A_all_second_box.md section 1 ends with "Nothing is claimed about growing modes"; fine. Section 4's "Z <= 0.978" is right: (1 - Z)^2 > 2 C R with R 1.13e-16 gives 0.9789.
- Commit message of `1dde7ce1c`: "7 to 15 times below Cauchy's estimate": 6.5 (e = 0) and 6.7 (e = 1e-4) at this center.
- A_all.md section 3: C_note is below the program's S'' (finding 6).
- `nk_point_rows_check.py` docstring: "same bits ... with OpenBLAS on x86" is false for the w column of `weighted` (finding 4).

## Proposed findings row

Status: proved (by hand, majorant series); kind: result; topic: certificate.

> The second-derivative bound of 1dde7ce1c, S''(r) <= 2(S(t) - S(0) - t S'(0))/(t - r)^2, is valid: the k-linear part of X'K(x0 + y) has norm at most the coefficient s_k of grow's majorant, by recursion on E and c. At the second solution's center an independent ball-arithmetic series gives S''(r) = 1.820e12, the program 1.840e12 (1.0105 times), Cauchy's estimate 1.199e13.

(372 characters.)

## Proposed issue comment

Review of the changes behind the 27 runs (rows left out and real moduli in `nk_point.py` 1b30b671c, the smaller C of 1dde7ce1c, the wrapper
`nk_box_join_curv.py`): the runs may go on. No wrong bound found. Note and code on `wip/i361-box-code-review`.

| item | result |
|---|---|
| rows below j0 - 1 | zero in every array of the chain (proof, and a check on whole arrays at e = 0, 1e-4, --cut); `--mutate=low` exits 1 |
| moduli in real numbers | its own rounding 2e-15 against an 80-bit chain; V bit-equal to b58842676; one ulp in the w column of `weighted` only, which no bound uses |
| smaller C | valid (proof, note point 4); an independent series gives S'' 1.820e12 against the program's 1.840e12; 72 times above the largest second difference measured |
| join with it | `nk_point.py` of the two commits differs in `curvature` and `slope` only; planted faults (Z raised, norms x10, wrong tag, C/2) all refused |
| open | check that X'.npy is symmetric under the reflection to the bit after `poly` (`box_code_review.py xsym`); pin `--source` and `nk_cert.py` in the wrapper |

## Setup finding

One row added to `~/.claude/findings/log.csv` (tool-gap): `fd` is not installed on this sprite.
