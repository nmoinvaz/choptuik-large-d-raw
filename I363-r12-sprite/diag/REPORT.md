# Report: the circle |x| = 12 of complex amplitude, by sectors (#363)

Branch `wip/i363-r12` in `~/w363d`, started 2026-12-22 09:07 UTC (`start.txt`), report written 12:25 UTC. Numerical
evidence at M = 3, ω∞. Nothing here is a proof, and the bound on σ_k is not proved.

## Verdict

**The circle |x| = 12 was not closed, so the route is neither closed nor refuted.**

- R = 5 with K = 4 repeats the known answer: the four junctions close (F_{±3} at most 2.7×10⁻¹⁰, S₁ at most 1.3×10⁻⁶),
  sup|S₁| = 127.339 (fit spread ±0.3; note: 127.34), winding 0. The controls fail as they must (exit 1).
- R = 12: two K = 16 sectors (0 and 15, arg x = −0.39 to 0.39 and the real ray to 12) were finished and meet at x = 12
  to F_{±3} 9.1×10⁻¹⁰ and S₁ 2.3×10⁻³ by two different paths; their arcs repeated at half the step give the same root
  (F_{±3} to 10⁻⁹, S₁ to 4×10⁻³ against a fit spread of 3×10⁻²). The other sectors stalled or crawled: Newton's solve of
  the tuning stops converging on the ray at arg −π/4 at |x| = 10.7 (|S₁| = 1.2×10⁵), on the arc at arg −2.10, and
  beyond 10.7i on both imaginary rays. Central differences in the Jacobian removed the stall beyond 9.3i;
  a matching radius held fixed, a quadratic predictor, a fresh Jacobian at every point and steps of 0.03 did not remove these. Two different paths stop at the same
  point of the circle (arg 0.47, x = 10.7 + 5.4i, ρ from 5×10⁻¹¹ to 7×10⁻⁷ within 0.006 rad), which fits a singular
  point of the family or a closing basin; not decided. I did not find the cause.
- The late-order read of S₁ has a fit spread above 30 % of |S₁| on most of what was reached (arcs from arg 0.11 to 0.47
  and −3.0 to −2.1, the +i ray beyond 5i). sup|G| is therefore not known on the circle: ≤ 3.2 where S₁ was read to
  30 % (allowed 68), and the forecast's maximum (17.6 at arg 2.0 to 2.6) was not reached.
- No winding number, no Cauchy coefficients, no c_{−k} for R = 12: they need the closed circle.
- The 25-minute sector of the task is not met: a K = 16 sector that does not stall takes 25 to 35 minutes.

## Branch commits (`git log --reverse 3ad73602..HEAD`; 3ad73602 is the rays script I was given; titles reworded once with filter-branch)

```
0fcc0117 complex_amp_rays: reject a non-finite S_1, check join's junctions
b8433c03 complex_amp_rays: guard S_1 relative to its change, add --rdx
fb2e95d6 complex_amp_rays: add compare, a sector at two steps
a0bf68c0 SOFTWARE: update the folder count of solver/inner_stokes
529262c3 complex_amp_rays: compare two sectors of different K
ca20994d complex_amp_rays: add --resume, guard S_1 only where it is resolved
909adce6 complex_amp_rays: start each arc piece at the last accepted step
0be23401 complex_amp_rays: read sector files past a cut line and repeated points
015c18ca complex_amp: central differences in the Jacobian for the sector runs
72d15d62 complex_amp_rays: forward differences at 2e-8 for the Jacobian
e20bc336 complex_amp_rays: central differences at 1e-7 for the Jacobian
cf1aca41 complex_amp_rays: quadratic predictor for the tuned family
8852cca0 complex_amp_rays: add cover, the reach of sectors against the forecast
080717b8 complex_amp_rays: tune again the last records a resume starts from
1505b351 complex_amp_rays: sens on the records of chosen sectors
7d958359 complex_amp_rays: cover reports the reading's error in G
19b1a9fe complex_amp_rays: add --r1 to hold the matching radius fixed
9dcbab17 complex_amp_rays: restore compare
3e37ba8b complex_amp_rays: compare two rays of the same angle
d3682819 complex_amp_rays: add wedge, one junction of an unfinished circle
a4c13a43 complex_amp_rays: replace the circle's row in the csv on a rerun
cdfb0189 complex_amp_rays: cover compares with the forecast where it is good
c1fb27dc proof: add P5_scope 7.9, the circle |x| = 12 by sectors (#363)
36a6ff90 complex_amp_rays: shorten two comments
463d0d94 complex_amp_rays: add --fresh; P5_scope 7.9 on the stalls' onset
```

Findings of the review of `complex_amp_rays.py`, numbered, and the commit that fixes each:

1. A non-finite S₁ (failed fit) passed every guard in `walk` → `reject a non-finite S_1`.
2. The guard on ln S₁ rejects every step of a ray that passes the zero x₀ = 7.397 (the real ray goes within 0.02 of it) → `guard S_1 relative to its change`.
3. `join` crashed on an unfinished sector, never checked that the arc grids and junction points agree, accepted a non-integer winding and wrote no csv → `reject a non-finite S_1, check join's junctions`, `replace the circle's row`.
4. Every arc piece began at the largest step and spent a failed attempt where the step is limited → `start each arc piece at the last accepted step`.
5. The S₁ guard acts on noise where the fit spread exceeds |S₁| (upper half circle) → `add --resume, guard S_1 only where it is resolved`.
6. `complex_amp.py`'s Newton Jacobian uses forward differences at 10⁻⁶ of F_3 and stalls at |Im x| > 9.2 → `complex_amp: central differences ...` (module constants, defaults unchanged, `check` exits 0), `central differences at 1e-7`.
7. A killed sector could not be continued → `--resume`, `read sector files past a cut line`, `tune again the last records`.
8. Linear predictor → `quadratic predictor` (4 to 40 times better on the recorded rays).

New subcommands: `compare` (sectors or `--ray`), `cover`, `wedge`, `sens --sectors`; options `--rdx`, `--r1`, `--fresh`. `SOFTWARE.md`'s folder count was stale at the start (`make_doc_index.py check` failed): `SOFTWARE: update the folder count`. The note: `proof: add P5_scope 7.9` (also corrects 7.0, 7.3, 7.5, 7.6, adds commands to 7.8) and the last commit. Patches: `~/out363d/patches/` (26, regenerated after the rewording; the older ones are in `patches_old/`).

## Commands, exit codes, decisive line

All from `solver/inner_stokes/` unless noted, `nice -n 10 ~/venv/bin/python`.

| command | exit | decisive line |
|---|---|---|
| `complex_amp_rays.py run 5 4 J DIR --dx=0.25`, J = 0..3 (4 processes) | 0 | `SECTOR 0 DONE: 356 residuals, 405 s` (1: 417 s, 2: 457 s) |
| `join 5 4 DIR` | 0 | `CIRCLE CLOSES`; sup_S 127.3387 at arg −0.834; junction F 2.7×10⁻¹⁰ max, S 1.3×10⁻⁶ max; winding 0.0 |
| `join 5 4 DIR --mutate=swap` | 1 | junction 0 `MISS` |
| `join 5 4 DIR --mutate=xshift` | 1 | junction 0 `MISS` |
| `wedge 5 4 DIR 3 --mutate=swap` | 1 | `F_+-3 2.0e+00 ... MISS` |
| `run 5 4 3 DIR_half --dx=0.125 --rdx=0.125` | 0 | `SECTOR 3 DONE: 804 residuals, 850 s` |
| `compare 5 DIR 4 3 DIR_half 4 3` | 0 | 32 shared points; F_{±3} 7.0×10⁻¹⁰ max, S₁ 1.1×10⁻⁵ max |
| `run 12 16 J DIR --dx=0.15 --rdx=0.25`, J = 0, 14, 1, 2 (pilot) | stopped by me | ~12 to 50 s a point; 14 stalled, 0/1/2 stopped at 22 min |
| `run 12 4 J DIR --dx=0.15 --rdx=0.25`, J = 0..3, then `--resume` ×6 | stopped by me | see 7.9.2 table |
| `run 12 16 15 DIR`, `run 12 16 0 DIR --resume` | 0 | `SECTOR 0 DONE: 494 residuals, 745 s`; sector 15 `arc 32/32` |
| `wedge 12 16 DIR 15` | 0 | `F_+-3 9.1e-10 ... S_1 2.3e-03 ... agree` |
| `run 12 16 15` and `0` again at `--dx=0.075` from the ray (`--resume`) then `compare 12 ... 16 15 ... 16 15` | 0, 0 | F_{±3} 9.5×10⁻¹⁰ and 4.3×10⁻¹⁰ max; S₁ 2.4×10⁻³ and 4.2×10⁻³ max |
| `wedge 12 16 DIR_half 15` | 0 | F 2.0×10⁻¹⁰, S₁ 7.5×10⁻⁴, `agree` |
| `compare 12 DIR_r235 16 14 DIR_half_r1 16 14 --ray` | 0 | |x| 10 to 12: F_{±3} 1.1×10⁻⁸ max, S₁ 7.5×10⁻⁷ max |
| `join 12 4 DIR_K4` | 1 | `FAIL: sector 0 has 38 of its 128 arc points` |
| `cover 12 4 DIR_K4`, `cover 12 16 DIR_K16` | 0 | sup\|S₁\| 1.27×10⁴ (K4), 2.19×10⁵ (K16); where the forecast is good, ratio median 1.024 (K4), 1.000 (K16) |
| `sens 12 16 DIR_K16 --sectors=15,0`, `sens 12 4 DIR_K4 --sectors=0,1,2,3` | 0 | κρ ≤ 1.8×10⁻³ (K16) |
| `complex_amp.py --M=3 check` | 0 | `PASS 1 ... 1.51e-11`, `PASS 2 6.37e-05`, `PASS 3 4.21e-05` |
| `complex_amp.py --M=3 --mutate=conj check` | 1 | three `FAIL` |
| `wrap_prose.py --since origin/main` | 0 | `0 of 155 files gained prose lines over 120` |
| `proof_status_lint.py` | 0 | `0 lines listed, 52 results in the reference` |
| `check_links.py` | 0 | `1661 links checked, 0 broken ... 0 split table rows` |
| `make_doc_index.py check` | 0 | `check: pass` |
| `check_la_sites.py` (in `solver/proof`) | 0 | `1458 sites, 1458 exempt, 0 left` |
| `check_numbers.py --selftest` | 0 | `33 of 33 input mutations rejected`, `6 of 6 own starting precisions are needed` (4 min) |

Experiments behind 7.9.3 and 7.9.4 (scripts and logs in `I363-r12-sprite/diag/`): `newton_exp2.py`/`2b` (Jacobian step
size), `sv_exp.py` (singular values along the +i ray), `noise_exp.py`, `noise2_exp.py` (residual noise), `newton_exp3/5/6.py`
(Newton from the predicted point), `r1_exp.py` (matching radius), `fit_exp.py` (the read at 10.7i).

## Forecast scoring (`~/out363d/forecast.md`)

Time per sector right (25 to 35 min against 20 to 25); the 09:28 forecast of a closed circle in 2 to 3 hours wrong, the
10:53 revision (not closed in the cap) right; sup|S₁| 9.2×10⁵ and sup|G| 17.6 and the winding not reached; junction
sizes inside the range for the one junction that exists; the forecast that S₁ agrees with the 22-term sum to M = 3's
truncation holds where the forecast is good (median 1.000, K = 16) and fails by a factor 5 on the negative real axis
past −9 (not separated: M = 3, or the forecast's last term).

## Not done

- The circle |x| = 12, so the junctions 0|1, 1|2, 2|3, 3|0 (and 14|15, 13|14), the winding number, sup|S₁| at arg −0.78, the
  Cauchy coefficients and c_{−k}.
- The half-step repeat of a whole R = 12 sector: the arcs of two sectors were repeated at half the step (the ray shared),
  the ray of sector 14 at half the step to |x| = 10.7 only.
- The effect of the matching radius r₁ on S₁ itself (a tune at another r₁ does not converge there); the cause of the
  stalls at |S₁| ~ 10⁵; a read of S₁ where the late-order fit is unresolved; R = 13; the K = 16 sector 1 (stalled at arc 7/32, arg 0.471, the point where K = 4 sector 0 stalled; no junction 0|1).
- No `check_numbers.py` quoted-number check was added: the numbers of 7.9 are in `data/complex_amp_rays*.csv`, not in a
  check (a machine-readable source exists for the junction, cover and sens numbers).

## Wrong or stale in the notes

- 7.5: "A full 2 × 2 Jacobian removes that stall ... so that wall was the solver's": the same Jacobian with forward
  differences at 10⁻⁶ stalled again at |Im x| > 9.2 (7.9.3); and "A guard on S₁ ... was not added" is now false (edited).
- 7.0 "double precision had not run out ... not by a wall": superseded for the real axis (followed to 12 here in 13
  minutes), but stalls elsewhere are not time caps (7.9). I added the sentence, did not delete the claim about R = 10 and 15.
- 7.6 item 1 ("about 630 points ... several hours", "double precision may be enough") replaced by the measured cost.
- The task's "sector ≤ 25 minutes" and "4 sectors at a time ... at most 4 hours" cannot both hold at R = 12 (a K = 16 sector
  is 25 to 35 minutes, 16 of them, with stalls on top).
- The raw-data checkout `~/choptuik-large-d-raw` has another agent's staged files (`I1201-mm5/`), so I did not commit
  there. My raw output is the untracked folder `~/choptuik-large-d-raw/I363-r12-sprite/` (sector jsonl and logs, the
  killed and superseded runs under `old/`, `killed/`, `*_part*.log`, `diag/`); t5 should copy it.
- Mistakes of mine to know about: two `kill`s hit my own shell (pattern in the command line), and one restart wrote
  to a sector file from two processes for 30 s; `read_records` drops the cut line and the repeated point, and the
  affected files are `R12K4/sector_R12_K4_{0..3}.jsonl`.

## Proposed findings row (351 characters)

F836 | 2026-12-22 | S₁ (M = 3, ω∞) on |x| = 12 of complex amplitude: circle not closed. R = 5, K = 4 closes (sup 127.339). At R = 12 two sectors (arg −0.39 to 0.39) meet at x = 12 to F 9e-10, S₁ 2e-3, and agree at half step; others stall (|S₁| ~ 1e5 at arg −π/4, arg −2.10, beyond ±10.7i). Late-order S₁ is unresolved beyond arg 0.1; sup|G| ≤ 3.2 where read (allowed 68). | numerical evidence | selection rule | #363

## Proposed issue comment

R = 12 by sectors (branch wip/i363-r12): not closed. Control R = 5, K = 4 closes: junctions F_{±3} ≤ 2.7e-10, S₁ ≤ 1.3e-6,
sup|S₁| = 127.339, winding 0; `--mutate=swap` and `xshift` exit 1. At R = 12 a K = 16 sector takes 25 to 35 minutes
(8 to 20 s a point); sectors 0 and 15 finished and meet at x = 12 (F 9e-10, S₁ 2e-3; same at half step). The others
stall: Newton's tuning stops converging at arg −π/4 beyond |x| = 10.7 (|S₁| 1.2e5), at arg −2.10, and beyond ±10.7i.
Found and fixed on the way: forward differences in the Jacobian (stall at |Im x| > 9.2), a log guard that fails at S₁'s
zero, NaN accepted. Not found: the cause of the remaining stalls (fixed r₁, central differences, quadratic predictor do not
remove them). The late-order fit of S₁ has a spread above 30 % of |S₁| on most of what was reached, so sup|G| is known only
where it was read (≤ 3.2, allowed 68) and not where the forecast puts the maximum (17.6, arg 2.0 to 2.6). Route: neither
closed nor refuted; next: a tuning that passes |S₁| ~ 10⁵ (double-double?) and a read of S₁ where it is small. Details:
proof/P5_scope.md 7.9.
