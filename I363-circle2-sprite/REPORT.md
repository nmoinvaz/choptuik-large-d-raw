# REPORT, #363 circle |x| = 12 with the contour chosen by code (t5/g), 2026-12-22 23:00 to 2026-12-23 ~01:45 UTC

## Verdict

The contour is now chosen by code, and the rule finds both poles that stopped the leg walk. **The circle was not closed.** Records exist for 5 of 16
sectors: 8, 9 and 15 whole, 10 to arg −2.0104 and 14 (run backwards from 15's ray end) to −0.538; 11, 12 and 13 were not run. *Numerical evidence* only.

- **Rule** (`complex_amp_cells.py`): the argument principle on polar cells, a cell clear only when the state returns after its whole boundary (mismatch
  < 1e-6) and the winding of Q is an integer ≤ 0 (resolved); non-clear cells are halved to 0.05 and their poles found by Newton on 1/Q. A band of half-width
  0.015 round a contour is tiled with small cells (a loop round a whole band does not return: the state grows along an arc, mismatch 3 even where nothing is inside).
- **Both poles found**: the near-axis pole at arg −2.4737, 0.9494 e^(−0.0042i); at −2.1842 the pole 0.9927 e^(−0.0996i), 4.3×10⁻⁴ r1 from the leg. Both tests exit 0, `--mutate=tol` exit 1.
- **Contour choice works** on sector 10: a switch at −2.260 to (0.6, −0.6, 1.04, 0), root moved by 5×10⁻¹⁵; it passed the stall of 7.11 at −2.10. The same run without the
  rule (`--mutate=band`) fails at −2.0895 (2 halvings of 243 s).
- **Where it stopped**: sector 10 at −2.0043: no contour among the 24 best-ranked of the family (18 480; also of 72 000 on the finer grid, rerun at 01:41 from −2.0104: the same stop) has a clear band.
  This is the choice, not shown to be a wall: 7.11's contour (0.7, −0.25, 1.08, −0.06) is off the grid, ranks low by the (conservative) cell clearance, and has a clear band (0.015) and the same root
  (Newton step 9×10⁻¹⁴) at −2.0104. Next: try more candidates (all that clear 0.03 by the band test, not 24), or accept a contour found by a local search from 7.11's. Sector 14 fails at
  −0.5401 to −0.5463 (Newton stops at a step of 10⁻³ to 5×10⁻⁴); its detour made no point. Sector 10's detour in x (out by 0.5, along 0.08 rad) passed, its return stopped at |x| = 12.4.
- **New finding**: the rays of 10, 11, 12 and 13 stall at |x| = 10.7 to 11.5 with the plain contour; on the −3π/4 ray (|x| = 10.7) a pole of the lower sum sits 10⁻³ from ξ = r1,
  the end point of every contour. So 10 and 14 were started from a neighbour's arc end (a chain), and their junctions with it are by construction.
- **S1**: 143 points of the lower half at |x| = 12 (286 with the mirror), 48 (55) resolved to 10 %. Max |S1| over the resolved 4.8×10⁵ at arg −0.538 (forecast 9.2×10⁵ at −0.78, not reached); sup |G|
  1.65 over the resolved, 68 allowed. No bound on σ_k: the circle is incomplete and most of the points between −3.14 and −2.0 are unresolved (fit spread 10 to 20 times |S1|).

## Branch (wip/i363-circle2) commits, newest first

```
(see git log; patches in ~/out363g/patches/0003..0010; 0001 and 0002 are the base's 7.11 commits)
proof: 7.12, the stop of sector 10 is the family's grid; finer grid in cells
proof: 7.12, the contour chosen by cells and the circle by sectors
complex_amp_sector.py: join, twocont and the tables of the circle run          (data/complex_amp_*.csv, SOFTWARE.md)
complex_amp_sector.py: initial step, faster contour choice, two-contour check
complex_amp_sector.py: detours round a stuck point, backward sectors, a finer contour family
complex_amp_sector.py: chains, the junction table and its control
complex_amp_cells.py: bands by rectangles, controls and a contour family
complex_amp_cells.py: pole finder by cells with a resolved winding
```
Raw folder `I363-circle2-sprite/` in the sparse clone ~/raw363 (commit 2977dcbf; patch ~/out363g/raw_patches/0001-*). INDEX.md not regenerated (sparse clone): run `make_index.py` in the full raw clone.

## Commands (from solver/inner_stokes; RAW = ~/raw363), exit code, decisive line

Known good point (step 1): `complex_amp_sing.py planted` exit 0 ("found ... error 9.8e-15"); `... map RAW/I363-stall-sprite/walk_arc08_path2b.jsonl 5 -1 --fa=0.7` exit 0 (4 of 4 poles, 26 s);
`... shift RAW/I363-r12-sprite/R12K4/sector_R12_K4_2.jsonl OUT t 0.02 156` exit 0 ("all pieces agree to 1e-07").

| command | exit | decisive line |
|---|---|---|
| `complex_amp_cells.py planted` / `--mutate=tol` | 0 / 1 | square round the pole: mismatch 2.0, W +1.000, occupied; away: 5.3e-15, clear / the pole square "clear" |
| `complex_amp_cells.py test RAW/I363-contour-sprite/walkc_4.jsonl - --arg=-2.4737 --expect=0.9506,-0.0063` / `--mutate=tol` | 0 / 1 | 11 of 11 poles confirmed; expected pole found to 2.3e-3 r1 / no poles |
| `... test ... --arg=-2.1842 --leg=-0.1 --expect=0.9875,-0.099;0.9768,-0.0307;0.9154,-0.0127;0.8123,0.0789` / `--mutate=tol` | 0 / 1 | pole 0.9927 e^(-0.0996i) 4.3e-4 from the leg; the other three to 2e-5 to 4e-5 / no poles |
| `complex_amp_cells.py bandtest RAW/I363-r12-sprite/R12K4/sector_R12_K4_2.jsonl 156` / `--mutate=tol` | 0 / 1 | clear at 0.005, occupied at 0.03, through the pole not clear / 0.03 "clear" |
| `complex_amp_rays.py run 12 16 J RAW/I363-circle2-sprite/R12K16 --dx=0.15 --rdx=0.25`, J = 8, 9, 15 (and 10, 11, 12, 13, stalled) | 0 for 8, 9; killed at 1150 s for the others | SECTOR 8 DONE 886 s; SECTOR 9 DONE 786 s |
| `complex_amp_sector.py go 12 16 10 FILE --seed=SECTOR9` (+ resumes) | 1 | switch at −2.260; reached −2.0104; stop "no contour of the family" at −2.0043; detour; stop |
| `complex_amp_sector.py go 12 16 14 FILE --rev --seed=SECTOR15 --seedray` (+ resumes) | 1 (timeout 124) | −0.538 reached, 4 failed steps, detour made no point |
| `complex_amp_sector.py go 12 16 15 FILE` (resumed once, after rays.py) | 0 | SECTOR 15 ARC DONE at 12.0 |
| `complex_amp_sector.py go 12 16 10 control_band/... --mutate=band --tmax=900` | 124 (timeout 1150 s) | halving at −2.0895 (243 s) twice: the plain contour does not pass |
| `complex_amp_sector.py join 12 16 RAW/.../R12K16 --sectors=8,9,10,14,15 --wrap=RAW/I363-r12-sprite/R12K16/sector_R12_K16_0.jsonl --mirror=3` | 0 | 8\|9 F 6.5e-12, S1 6.2e-9; 15\|0 F 5.3e-10, S1 7.9e-4; 48 of 143 resolved |
| `... join ... --sectors=8,9 --mutate=swap` | 1 | 8\|9 F 2.4: FAIL |
| `... symm RAW/.../sector_R12_K16_8.jsonl -3 -12 -22` / `--mutate=noswap` | 0 / 1 | mirror a root to 1.8e-16, S1 to 5.7e-13 / "converged False", S1 off by 0.86 |
| `... known NEW OLD x` at −12; at 12; at 12e^(−0.393i); `--mutate=shift` | 0; 0; 0; 1 | F 7.5e-11, S1 1.7e-10; F 1.2e-9, S1 3.1e-3; identical to the bit (a deterministic rerun); "no record at it" |
| `... twocont FILE K` for 8, 9, 10, 14, 15 | 0 each | Newton step of the second contour 1.9e-13, 5.3e-13, 1.6e-14, 8.1e-12, 6.4e-13 |

Lints (from the root, solver/proof for the last; ~/out363g/lints.log): `wrap_prose.py --since origin/main` 0, `proof_status_lint.py` 0, `check_links.py` 0, `make_doc_index.py check` 0
(after `write`: SOFTWARE.md changed), `check_csv_makers.py` 0, `check_la_sites.py` 0. `check_numbers.py --selftest`: see ~/out363g/check_numbers_selftest.log.

## Not done

- Sectors 11, 12, 13 (the rays stall; not started as chains because 10 did not finish); the end of 10 (−2.0043 to −1.963) and 14 (−0.538 to −0.785); the winding of the whole circle; the upper half
  (only the mirror at 3 points and S1 mirrored at the points read); S1 resolved on 8, 9, 10; 12e^(−iπ/4) known point; the Cauchy bound (the circle is incomplete).
- The detour was tried in two places; its return leg stopped. The 3-hour cap was the limit, together with long failing Newton steps (6 to 9 min each at |S1| ≥ 3×10⁴).
- A finer family (legs 0.05 rad, outer arcs 0.02; 72k contours) run on sector 10 from −2.0104 (`sector_R12_K16_10_finer.jsonl`, `sector_10_finer.log`) stops at the same point (the 24 best by cell clearance again).

## Anything wrong in the notes

- 7.11 gives the pole at arg −2.184 as 0.9875 e^(−0.099i); it was read off a scan along the leg. The cells give 0.9927 e^(−0.0996i) (4.3×10⁻⁴ from the leg, as 7.11 says).
- 7.11 and 7.9.3 take the stall of the rays at |x| = 10.7 (−π/4 and −3π/4) as a singularity crossing the arc; on the −3π/4 ray the cells find a pole 10⁻³ from the matching point ξ = r1 itself.
- 7.11's "a moved contour is needed ... to at least −1.67" stands (the plain contour stalls at −2.0895), but this run did not reach beyond −2.0104.

## Proposed findings row (status: numerical evidence)

`#363: argument-principle cells find the lateral sums' poles without a scan (both poles of 7.11's stalls, 11 of 11 confirmed); a contour chosen by code passed the −2.10 stall; |x| = 12 closed on sectors 8, 9, 15 only, max |S1| read 4.8e5 at −0.538 (not the circle's); no bound on σ_k` (about 330 characters)

## Proposed issue comment

Cells with a resolved winding (`complex_amp_cells.py`) replace the pole scan: a cell is clear only when the lateral sum returns after its whole boundary and the winding of Q is resolved. It finds the near-axis pole at −2.4737 and the one 4.3e-4 from the leg at −2.1842 (both tests exit 0, `--mutate=tol` exit 1). `complex_amp_sector.py` chooses the contour from a family, checks a band of 0.015 round it at every point, and passed the stall at −2.10 (one switch at −2.260). The circle |x| = 12 is not closed: sectors 8, 9, 15 are whole, 10 reached −2.0104, 14 (backwards) −0.538, 11 to 13 not run. Sector 10 stopped at −2.0043 when the choice failed (24 best-ranked contours, also on a finer grid), although 7.11's contour has a clear band and the same root at −2.0104; the plain rays of 10 to 13 stall at |x| = 10.7 to 11.5 (a pole 10⁻³ from ξ = r1 on the −3π/4 ray). S1 is resolved to 10 % at 48 of 143 lower-half points, none between −3.14 and −2.0; max resolved |S1| 4.8e5 at −0.538, sup |G| 1.65 over them (68 allowed). Next: try more candidates by the band test on sector 10, chain 11 and 12, run 13 backwards from 14, and read S1 with late orders in multiprecision. Numerical evidence only. Raw: `I363-circle2-sprite/`.
