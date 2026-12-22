# REPORT: #361 the plain majorant for every order, a super-solution and the late level

Start 2026-12-22 21:35 UTC (`~/out361k/start.txt`). Branch `wip/i361-super` in `~/w361k`. Patches in `~/out361k/patches/`.

## Verdict

**Neither step closes. Conjecture C is not proved.** I closed what could be closed by finite arb computation, and located the first inequality that
I cannot prove for each step.

1. **Referee (step 1 of the task).** Lemma P (the plain recursion x_{l+1} = a_l x_l - b_l, no E term) holds on the K = 17 dump to 8.3e-74, built from the
   *dumped* g and s. The dump's g and s are the recursions of 10.10.1 to 1.3e-73. The self-contained float majorant dominates |x_{nu,l}|, l < 25,
   nu <= 17, by at least 1.0755 (1.80 at nu = 17). No gap in Lemma P or M themselves. Two sentences of 10.14 are narrower than written (below).
2. **Every nu above 99.** Arb table from x_1 alone: per-step <= 0.0092270 for nu = 21..2001 (certified for the majorant, conditional on H1).
   A geometric template (q = 1/50, N0 = 99, weight (99/nu)^2, shape u_l nu^(2l)) closes for every odd nu in (99, 5101] (5049 = 51 N0 is the order above which every monomial has a tail factor): worst X_nu(0)/template 0.4707 at nu = 101,
   5.5e-5 at nu = 1001, 2.1e-6 at nu = 5101. q = 0.0095 (w = 1) closes to 501, q = 0.009 fails at nu = 101. **The tail is not proved.** The first inequality I cannot
   prove is Lemma Z (10.15.2): the nu-uniform bound of the one-tail-factor channels. Size is not the obstacle: the one-tail-factor part is
   1 - 2e-16 of the template value (`--linshare`), the margin falls like nu^-2.
3. **H1 above nu = 17: not proved.** The plain recursion has no minimal solution (T^nu and T^1 are of one size), so a late bound cannot come from it; the majorant's own
   late level grows with L0 (X_b of order 3: 0.277 at L0 = 25, 1.331 at 150). A bound |u_nu(100)| <= 2.5^nu would suffice (Ymax = 7e40 at nu = 99), and nothing here gives it:
   it needs the explicit O-constants of hypothesis (A) (10.10.4, last paragraph), which are not available.
4. **What it would prove:** the upper half of Conjecture C, |f_nu| <= X_nu(0)/2 ~ 0.00923^((nu-1)/2), for the model of 10.10.4 only (first tuned order, no psi term, real omega), and only if H1 and Lemma Z held.
   (star) also needs a lower bound on |f_nu| and theta_nu -> theta_inf.

## Branch's commits (f03e51e2..HEAD; 0001-0003 of the patches are the base's)

```
36204b2a notes: add P6_route3 10.15, the plain majorant for every order (#361)
bc096c4e route3_super.py: add --linshare, the tail factors of the template (#361)
31f4ca6d check_la_sites.py: exempt route3_super.py (#361)
c05ecee1 route3_super.py: add --l0drift, --peak and --tailconst (#361)
d91728d3 route3_super.py: plain majorant, template closure, referee, H1 (#361)
```
Also `notes/P6_route3.md` section 10.15 (100 lines) and `SOFTWARE.md` (the generated file count, `make_doc_index.py write`) are in the last commit.

## Commands (from `solver/proof`, `nice -n 10`, exit code first)

```
0 | route3_super.py --referee /home/sprite/out361k/F17.json |     smallest ratio 1.0755 (ok, bar 1)
1 | route3_super.py --referee /home/sprite/out361k/F17.json --mutate=flip_b |     worst relative defect over nu = 3..17, l < 120: 2.00e+00 (FAILS, bar 1e-60)
1 | route3_super.py --referee /home/sprite/out361k/F17.json --mutate=drop_k2 |     smallest ratio 0.0000 (FAILS, bar 1)
0 | route3_super.py --table 99 | largest per-step bound over nu = 21..99: 0.0092270 (at nu = 21) against 0.0373 (= r_max^2): ok
1 | route3_super.py --table 99 --mutate=grow | largest per-step bound over nu = 21..99: 0.0400042 (at nu = 21) against 0.0373 (= r_max^2): FAILS
1 | route3_super.py --table 99 --mutate=level_big | largest per-step bound over nu = 21..99: 17137311402899999947751424.0000000 (at nu = 21) against 0.0373 (= r_max^2): FAILS
1 | route3_super.py --template 99 201 1/50 2 1.02 --mutate=q_low | worst X(0)/template over the range: 8.2476; worst shape ratio: 8.2476; FIRST FAILURE at nu = 101 (X0 ratio 1.046, shape ratio 1.0491)
1 | route3_super.py --template 99 201 1/50 2 1.02 --mutate=grow | worst X(0)/template over the range: 2.5292e+15; worst shape ratio: 2.6338e+15; FIRST FAILURE at nu = 101 (X0 ratio 2.0408, shape ratio 2.0467)
0 | route3_super.py --l0drift 99 25 40 60 90 150 | | 150 | 0.0092362 | 9.240550e-03 | 2.014949e-100 | 1.3308 | 0.6000 |
0 | route3_super.py --peak /home/sprite/out361k/F17.json | | 17 | 9 | 0.0268 | 2.12e-08 | 1.38e-07 | 10 |
0 | route3_super.py --h1scan /home/sprite/out361k/F17.json 99 25 50 100 | | 99 | 1.982e-100 | 7.214e+40 | 2.381e-63 | 3.03e+103 |  |  |
1 | route3_super.py --h1scan /home/sprite/out361k/F17.json 41 25 --mutate=level_big | | 41 | 1.983e-41 | 1.209e+01 | 1.050e+08 | 1.15e-07 FAILS |  |  |
0 | route3_super.py --tailconst 99 1/50 | Q = 0.0200000: C = 2.40820e-16, ||h||_1 = 13.1032, ||h||_1^50 = 7.393e+55
```
Long arb runs (logs in `~/out361k/logs/`): `--table 1001` exit 0, `--table 2001` exit 0 (largest per-step 0.0092270 at nu = 21),
`--template 99 1001 1/50 2 1.02` exit 0 (worst 0.47071), `--template 99 1001 1/50 0 1.02` exit 0 (0.45226), `--template 99 501 19/2000 0 1.02` exit 0 (0.95212),
`--linshare 99 501 1/50 2 1.02` exit 0 (nu = 501: no tail factor 1.6e-71, one 2.2e-4, two or more 4.0e-19), `--linshare 99 201 1/1000 2 1.02` exit 1 (control),
`--template 99 5101 1/50 2 1.02`: exit 0, closes for every odd nu in (99, 5101]; worst X_nu(0)/template 0.47071 (nu = 101), 2.1271e-6 at nu = 5101, worst shape ratio 0.47207 (log template5101.clean.log).
Lints from the root: `wrap_prose.py --since origin/main` exit 0, `proof_status_lint.py` exit 0, `check_links.py` exit 0, `make_doc_index.py check` exit 0 (after `write`), `check_la_sites.py` exit 0 (after the exemption).

## Controls (each exit 1, in the summary above)
`--referee --mutate=flip_b` (b of the wrong sign: defect 2.0), `--mutate=drop_k2` (channel k = 2 left out: majorant below the truth), `--template ... --mutate=q_low`
(first failure nu = 101, 1.046), `--mutate=grow` (2.04), `--table --mutate=grow` (0.0400042), `--table --mutate=level_big` (1.7e25), `--h1scan --mutate=level_big`.
**The w = 1 control does not exist**: with p = 0 the finite range closes (0.4523), the weight is needed only by the tail lemma, which is not written.

## Not done
Lemma Z (the tail nu > 5101); H1 for nu > 17 (no data above 17: the tables stop there); a second implementation of the majorant (the float `Maj` and arb agree to 7 digits, same recursion);
omega off its physical value; the monotone tail bound the task asks for in `route3_super.py` (it certifies a finite range only).

## Anything wrong in the notes
- 10.14.3, row "L0 = 25, 40, 60, 90: X_nu(0) unchanged to 5 digits": true for one step from the tables, false for the run from x_1 (`--l0drift`: X_3(0) 9.2232e-3 to 9.2406e-3,
  X_99(0) 1.917e-100 to 2.015e-100 from L0 = 25 to 150; per-step max 0.0092270 to 0.0092362). The bar 0.0373 is not at risk.
- 10.14.3, H1 "slack 10^4 to 10^27": measured past the peak of the true |u_nu| (l* = 3..9 for nu = 3..17, about nu/2 + 1.5), so for nu >~ 47 the arb run's L0 = 25 lies before it. The sensitivity slack (Ymax/X_b >= 1e23 for nu >= 41) is what carries over.
- 10.14.3 "per step 0.0961 per unit" vs table: consistent. The arb table's last digits come from `MajA` (bisection in float for the level, fine to nu ~ 450; `MajB` of the new script does it in closed form, same numbers to 8 digits, and runs to nu = 2001).
- Process: `check_la_sites.py` needed an exemption for the new script (done, one commit); `make_doc_index.py write` updated SOFTWARE.md's count by one.

## Proposed findings row (<= 400 characters)
F-361-super | numerical evidence + certified finite range | The plain majorant's per-step ratio is <= 0.0092270 (arb, from x_1, nu = 21..2001) and a geometric template (q = 1/50) closes for odd nu in (99, 5101], both conditional on H1. The tail and H1 for nu > 17 are open (the plain recursion has no minimal solution); Conjecture C is not proved (10.15).

## Proposed issue comment
#361: 10.15 is on `wip/i361-super`. Neither open step closes. Lemmas P and M re-derived and rechecked on the dump (defect 8e-74, domination >= 1.0755). Arb: the plain majorant is <= 0.0092270 per step to nu = 2001; a template with q = 1/50 closes to nu = 5101 (conditional on H1), margin falling like nu^-2, and the one-tail-factor channels carry 1 - 2e-16 of it. Not proved: the nu-uniform tail (Lemma Z) and H1 above nu = 17 (the plain recursion has no minimal solution, the majorant's late level grows with L0, needed: |u_nu(100)| <= 2.5^nu, true about 0.0925^nu). Two statements of 10.14.3 are narrower than written (L0 independence, H1 slack). Conjecture C stays open.
