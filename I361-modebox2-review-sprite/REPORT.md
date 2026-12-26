# REPORT: mbox2rev, review of the mode count for every real D from 1113.11 to 2002 (#361, P13)

Machine choptuik-sprite2. Start 2026-12-26 03:37 UTC, end 04:16 UTC. Branch `wip/i361-mbox2-review`, patches in
`~/outmbox2rev/patches/` (5). The review is `proof/A_all_modes_box2_review.md` (148 lines).

## Verdict

**The two lines hold on the records, and I found no fault in the argument or in a bound. "Exactly one growing mode for
every real D ≥ 1113.11" is not yet *certified* as worded.** Three open points, none a fault in the lines:

1. **Range.** The box ends at D = 10018/9 = 1113.111…. D = 1113.11 lies outside it (e = 9.00009e-4). Say D ≥ 1113.12.
2. **Code.** The records come from `mode_box.py` sha256 c69e7c2db6dc. Main's file has a 5-term series in `tails` where
   the run has n terms (q^(n+1) < 1e-16). The run's version is a bound and is needed: with main's, the rest 5.5e-8 times
   XA (up to 3.0e7) moves a column by up to 1.10, so 49 of 70 stored pieces would be at 1 or above (estimate from stored
   numbers, `mode_box2_check.py tails --terms=main`, exit 1). Commit the run's version to main.
3. **Join.** Ω of this box at e = 1/2000 is within 2.9e-18 of the first box's (radius 6.14e-13). The Y part of the join
   (`nk_box_join.py`) was not run: the first box's `poly.json` is not in the files I was given.

With these closed it is *certified*; trusted code is listed in the review.

## Commits (on top of fe1d615cd)

```
308877ebb mode_box2_check: add the sub-box and omega checks of the second box
45b7e2634 mode_box2_check: add review wrapper and kbound check
6789f6638 mode_box2_check: add the field-file check against the center
71222bc60 mode_box2_check: add the tails-series check
ae2074863 proof: review the second box of the mode count (D 1113.11 to 2002)
```

## Commands, exit codes, decisive lines

Raw logs: `~/outmbox2rev/logs/`. `P` is `poly/a.json` (box2a.poly.json.xz unpacked), `F` is `center/f2a.npz`.

| # | command | exit | decisive line |
|---|---|---|---|
| 1 | `diff` run vs main `mode_box.py` | 1 | two differences, as the task says (lines 130 to 139 and 406) |
| 1 | `mode_box2_check.py kbound F lines/a_*.jsonl` | 0 | k−1 run 5.3291e-15, need 5.2623e-15, +6.7e-17; worst column + 0.053 errors = 0.965734 |
| 1 | the same `--mutate=low`, `--mutate=w` | 1, 1 | k short by −3.8e-16, −1.3e-15 |
| 1 | `mode_box2_check.py tails F lines/a_*.jsonl --terms=run` / `--terms=main` | 0 / 1 | 0.9657 / 2.0561, 49 pieces ≥ 1 |
| 2 | `mode_box2_check.py poly p.json a.json 1/2000 13/10000 1/2000 9/10000 --rcert=1.31e-14 --rfields=2e-14` | 0 | Y 1.67e-32, Ê 2.8e-34, ω 4.1e-45; 1.31e-14 + 1.7e-32 < 2e-14 |
| 2 | the same with `--mutate=shift`, `drop`, `bigr` | 1, 1, 1 | 5.7e-11; last order left out; rfields = rcert |
| 2 | `mode_box2_check.py omega nk_box1.json nk_box2.json p.json` | 0 | 2.9e-18, 2.85e-18; 7.6e-18 over the box |
| 2 | the same `--mutate=shift` | 1 | 1.0e-8 |
| 2 | `mode_box2_check.py fields F a.json 1/2000 9/10000` | 0 | 2.2e-14 at 12 nodes |
| 2 | the same `--mutate=shift` | 1 | 2.4e-5 |
| 2 | `mode_box2_check.py cert join41.log cert_sub.json --lo=1/2000 --hi=9/10000` | 0 | radius 1.31e-14, Z 0.7214, C 5.41e+08 |
| 3 | `mode_path.py F lines/a_m01_*.jsonl --re=-0.1`; `a_p15.jsonl --re=1.5` | 0, 0 | 53 pieces 0.9657; 17 pieces 0.9491 |
| 3 | the same with `--mutate=drop`; `--mutate=short` | 1 1; 1 1 | gaps 1.7564 to 1.9293; 0.549 to 0.614 |
| 3 | `mode_box.py check F 30 17`; `--mutate=energy`; `--mutate=half` | 0; 1; 1 | 1.4e-15; 3.5e-4; 1.3e-1 |
| 3 | `mode_box_review.py cover` with `--cert=join41.log` | 1 | KeyError 'radius' |
| 3 | `mode_box_review.py cover` with `--cert=data/nk_box2.json` | 1 | box and radius 2e-14 not covered |
| 3 | `mode_box_review.py cover P R… --re=-0.1 / 1.5 --fields=F --cert=cert_sub.json` | 0, 0 | 53 and 17 records, ν 0.4434, 0.4422 |
| 3 | the same `--mutate=drop` | 1, 1 | gap at Im 1.7564; 1.7320 |
| 3 | the same `--mutate=far` (one field file) | 0, 0 | inert: needs `--fields2` |
| 3 | `cover` Re 1.5, `--fields2=F --poly2=P --cert2=cert_ctl.json` (radius 2e-14, a control); `--mutate=far` | 0; 1 | distance 0 → 1.0e-8 |
| 3 | `mode_box2_check.py review back P --box=1/2000,9/10000`; `--mutate=box` | 0; 1 | 3.0e-15 at most; 1.7e-2 |
| 3 | `review node P`; `--mutate=noE` | 0; 1 | 2.1e-16; 2.0e-1 |
| 3 | `review norms P norms_sel.jsonl --e=7/10000 --J=30 --points=9`; `--mutate=noE` | 0; 1 | worst 0.174%; 97.3% |
| 4 | `mode_box.py sides F 60 31 --re=-0.1`, run's and main's code | 0, 0 | b 94.4; 0.2648, 0.4174 |
| 4 | the same `--re=1.5` | 0, 0 | 0.2503, 0.3819 |
| 5 | `review count P --e=1/1500 --a=-0.1 --want=3`; `--a=1.5 --want=1` | 0, 0 | 3.000000; 1.000000 |
| 5 | the same at `--e=9/10000` and `--e=1/2000` | 0 × 4 | 3, 1 |
| 5 | `count` `--e=1/1500 --a=-0.1 --want=2`; `--want=3 --mutate=noE` | 1; 1 | FAIL want 2; count 1 |

Not run: `mode_box_review.py back/node/norms` unmodified (the first box's map is hard-coded; see the review, section 3).
`weights`, `moved` of the review were not asked and not run.

## What is not done

- The Y part of the join of this box with the first box (needs box1's `poly.json`; command in the review, section 2).
- A rerun of the records with main's code (the column estimate is from stored XA, not a rerun).
- `nk_box.py margin` and a reproduction of join41's radius by its code (the log names no commit).
- `mode_box_review.py moved` on this box (the first review did it for the first box; the 1e-15 question is answered by
  exact arithmetic on the float value, not by a perturbation test).

## Wrong or odd in the notes and programs

- "D ≥ 1113.11" (the box ends at 1113.1111…); `mode_path.py` prints the end rounded down.
- `A_all_modes_box.md` quotes 43 pieces, 0.9661 and 17, 0.7552: the first box's numbers.
- `sub_box.py`: leaves Ê out of its check, and weights Y by ρʲ a second time. Fine here.
- `mode_box_review.py cover`: cannot read `join41.log`; `far` inert without `--fields2`; the sub-box needs a cert of its
  own box. `Center.at`, `back` and `node` are written for the first box.
- `join41.log`'s CLOSES line rounds the radius down (1.3e-14; the Z line has 1.31e-14).
- `data/nk_box2.json` is the older certificate (radius 3.35e-11).
- Findings row added to `~/.claude/findings/log.csv` (tool-gap).

## Proposed findings row (status: *numerical evidence* for the join, *certified* for the lines once 1 to 3 close)

F-new, #361, second box 1/2000 ≤ e ≤ 9/10000: the lines Re λ = −0.1 and 1.5 pass on 53 and 17 pieces (0.9657, 0.9491),
independent norms agree to 0.17%, the count gives 3 and 1 at e = 1/2000, 1/1500, 9/10000. Open: Y join with box 1, main's
`tails` has 5 terms and would give columns ≥ 1, D ≥ 1113.12 not 1113.11. (330 characters)

## Proposed issue comment

Review of the second box (1/2000 ≤ e ≤ 9/10000), proof/A_all_modes_box2_review.md on wip/i361-mbox2-review.

The lines hold on the records. mode_path exits 0 on both (53 pieces, 0.9657; 17 pieces, 0.9491) and 1 with the mutations;
cover, sides, check, norms (worst 0.174% at 9 pieces) and the direct count (3 and 1 at e = 1/2000, 1/1500, 9/10000) agree.
The sub-box polynomials differ by 1.7e-32, and 1.31e-14 plus that is below the fields' 2e-14. The summand 1e-15 in k is not
needed by the run's float (it is a bound by 1.3%) and would change a column by at most 4e-4.

Three open points before the word *certified*: (1) the box ends at D = 10018/9, so write D ≥ 1113.12; (2) the records were
made with mode_box.py c69e7c2db6dc, whose `tails` sums n terms; main's has 5 and would not reproduce them (columns ≥ 1 on
an estimated 49 of 70 pieces), so commit the run's version; (3) run nk_box_join.py between the first box and box2p, since
only ω (2.9e-18) could be compared here.
