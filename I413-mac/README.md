# I413-mac: lemma 6a(5)'s rho_6a with a preconditioned enclosure of G_slow^-1

Machine: the coordinator's MacBook Air (Apple M5, fanless, shared with other work); one process at a time, nice 10,
one thread. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/413. Code: choptuik-large-d branch
wip/i413-precond-inv (aa45e999: the preconditioned inverse; 828a242a: the Bscale mutation; 888b055c: mutations_M.py;
the criteria below were pushed at c1e68efb/57c9bad1/04bb658b, which differ only in a guard for a singular midpoint).
Python 3.14.7, python-flint 0.9.0, FLINT 3.6.0 (versions.txt).

## Inputs

- `I103-macm3/B_M5_sub1e-18.json`: #103's B, made at x^ (7a36683 format, no `lohner_order`). `--load-B` has refused
  it since d4992d0f (#1155), so the runs use `B_M5_sub1e-18_I103_order24.json` here, a copy with `"lohner_order": 24`
  and a `note` added and nothing else changed (`label_order.py`, which checks that). I103's .cmd files set no
  LOHNER_ORDER, and lemma6_jump_M.py at 700da3ae, the code of that run, took `int(os.environ.get("LOHNER_ORDER",
  "24"))`. The same for `B_M5_sub1e-20w.json` (an extra row).
- `I381-mac/B_M5_sub1e-18_phat.json`: #381's exact B at p^ on #103's sub-box 1e-18 (in-memory rho_6a 0.2105056). It
  stands in for I104's B, which the issue names: `--load-B` refuses I104's B (no `lohner_order`), as #381 found.
- The box files `I103-macm3/A_M2_6a_M5_sub1e-18.json` (and `_sub1e-20w.json`) with `--x` = their `p`, since the
  centre guard refuses any other centre. So the rows on #103's B are the final step at p^ on a B made at x^, #39's row
  "p^ (the final step only)", which gave 0.079007505561.
- Extra: #104's B (`I104-win2/B_M5_sub1e-18.json`, win2, at x^, no `lohner_order`; its run_i104.sh sets no
  LOHNER_ORDER and ran 700da3a), as `B_M5_sub1e-18_I104_order24.json`, with its box file (byte-identical to #103's);
  `run_i104.sh` (added after the first runs, no new criterion).
- Extra: the stored certificates' B, `I1159-mm5/step5-MC/lemmas_M_runs/lemma6a_M3_cert_B.json` and
  `lemma6a_M5_cert_B.json`, with the repository's `data/A_M_6a_M3_1e-10_in.json` and `data/A_M2_6a_M5_sub1e-18.json`.

## Pass criteria, written before any run that measures rho_6a (a miss is reported, not fixed)

1. rho_6a <= 0.08 on #103's B (sub-box 1e-18) and on #381's B: `lemma6_jump_M.py --M=5 --load-B=...` exits 0 and
   prints the value.
2. On each B, the preconditioned enclosure of G_slow^-1 overlaps acb_mat.inv's in every entry (the run prints "the two
   overlap in every entry: True"); both largest radii are recorded.
3. `mutations_M.py --raw=<this clone> --only=jump_M5,jump_M5_partial,jump_M5_coords,jump_M5_Bscale` exits 0: the
   clean run passes, partial is caught (exit 0), coords fails (exit 2, rho_6a >= 1), Bscale is caught (exit 0,
   rho_6a >= 1).
4. Planted truth: `lemma6_jump_M.py --inv-selftest` exits 0, and with `--mutate=dropE` and `--mutate=perturbR` exits 0
   (caught); the same through `mutations_M.py --only=jump_inv_planted,jump_inv_dropE,jump_inv_perturbR`, exit 0.
5. `check_la_sites.py` exits 0 with 0 sites left, and `check_la_sites.py --selftest` exits 0.

Expected, not a criterion: rho_6a close to #39's review (0.0790075 on #103's B at x^, 0.079007505561 at p^), and above
the float evaluation at the midpoints, 0.0789.

Recorded with no pass criterion: the M = 3 certificate's coords control (`step5_inventory.py` `jump_M3_coords`, exit 2
with rho_6a 1.058 under acb_mat.inv; proof/A_lemmas_M.md says it is caught on the certificate's box). If the tighter
inverse brings it below 1, that is reported as a discrepancy with step5_inventory.py and the notes.

## Results

All runs on 888b055c (`run_i413.sh`, `run_i104.sh`; exits in exits.txt and exits_i104.txt), and the same inputs on
the code before #413, c14f7154 (`run_base.sh`, `base_*`). Each `--load-B` run takes 1-4 s. Table from `summary.py`
(summary.txt):

| B | rho_6a before (acb_mat.inv) | rho_6a after (preconditioned) | delta | largest radius of G_slow^-1, acb_mat.inv / preconditioned | overlap in every entry | max |G_slow^-1| before / after |
|---|---|---|---|---|---|---|
| #103's B, sub-box 1e-18 (x^; final step at p^) | [0.2309898799599005404... | [0.0790075064204824107... | 4.9689e-04 | 4.1129e+00 / 1.0975e-04 | True | 5.9186 / 1.5381 |
| #381's exact B at p^, sub-box 1e-18 | [0.2105055979176687391... | [0.0790021937402060021... | 5.2304e-04 | 3.6311e+00 / 1.1634e-04 | True | 5.2373 / 1.5381 |
| #104's B (win2), sub-box 1e-18 (x^; final step at p^) | [0.2181093596203751079... | [0.0790069097312366306... | 5.2864e-04 | 3.8047e+00 / 1.1796e-04 | True | 5.4828 / 1.5381 |
| #103's B, sub-box 1e-20w (x^; final step at p^) | [0.0880144866410868512... | [0.0789487012684555085... | 6.2516e-05 | 4.6770e-01 / 1.3788e-05 | True | 1.5606 / 1.5381 |
| I1159-mm5/step5-MC lemma6a_M5_cert_B (p^) | [0.2105055979727290298... | [0.0790021937402065030... | 5.2304e-04 | 3.6311e+00 / 1.1634e-04 | True | 5.2373 / 1.5381 |
| I1159-mm5/step5-MC lemma6a_M3_cert_B (M = 3) | [0.0412105609412697464... | [0.0340536378884554677... | 6.9246e-02 | 4.7919e-02 / 2.0234e-02 | True | 1.6187 / 1.5851 |

| B | partial | coords | Bscale |
|---|---|---|---|
| #103's B, sub-box 1e-18 (x^; final step at p^) | G_slow not square | 1.715e+00 (< 1: False) | 3.392e+00 (< 1: False) |
| #104's B (win2), sub-box 1e-18 (x^; final step at p^) | G_slow not square | 1.715e+00 (< 1: False) | 3.392e+00 (< 1: False) |
| #103's B, sub-box 1e-20w (x^; final step at p^) | not run | not run | not run |
| I1159-mm5/step5-MC lemma6a_M3_cert_B (M = 3) | G_slow not square | 9.279e-01 (< 1: True) | 1.849e+00 (< 1: False) |

coords before (acb_mat.inv): I103_sub1e-18 3.412e+00 (< 1: False), cert_M3 1.058e+00 (< 1: False)

1. **Met.** rho_6a = 0.0790075064 on #103's B and 0.0790021937 on #381's B, both <= 0.08 (before: 0.2309898800 and
   0.2105055979). Margin to 0.08: 1.2%.
2. **Met.** On all six B the two enclosures of G_slow^-1 overlap in every entry. acb_mat.inv's largest radius is
   4.11 on #103's B (as #39 found), the preconditioned one's 1.10e-4.
3. **Met.** `mutations_M.log`: 17 of 17 verdicts as registered, exit 0 (jump_M5 0.0790; partial: G_slow 13 x 17;
   coords 1.715, exit 2; Bscale 3.392, exit 0). The same on #103's and #104's B (table).
4. **Met.** inv_selftest exit 0: A^-1 inside on the point case (largest radius 1.3e-93, acb_mat.inv's 3.0e-81); A^-1
   and four vertices inside on A +- 2^-40 (radius 1.06e-5, acb_mat.inv's 722; ||A|| ||A^-1|| about 4.4e5). dropE and
   perturbR put every true inverse outside, exit 0 (caught).
5. **Met.** check_la_sites.py: 0 left, 0 stale exemptions, exit 0; --selftest exit 0 (SELFTEST PASS).

Expected values: #103's B at p^ gives 0.0790075064, #39's review 0.079007505561 (8.6e-10 lower; this reload widens
each 7a36683 radius by up to 5.45e-9 relative, the review's by 1e-20). Above the float value 0.0789.

**Discrepancy: the M = 3 certificate's coords control is no longer caught.** On the stored M = 3 certificate's B
(I1159-mm5/step5-MC) the coords mutation gives rho_6a = 0.928 < 1 (exit 0), against 1.058 (exit 2) with acb_mat.inv
(base_cert_M3_coords.log). The catch rested on acb_mat.inv's overestimate. `step5_inventory.py` `jump_M3_coords`
expects exit 2, and proof/A_lemmas_M.md (Summary, section 8) says the mutation is caught on the certificate's box.
At M = 5 it is still caught (1.715), and Bscale is caught at M = 3 (1.849). Not changed here.

Also: #103's, #104's and #381's B of the sub-box 1e-18 now give rho_6a within 7e-7 of one another (0.07900219 to
0.07900751), where acb_mat.inv gave 0.2105 to 0.2310. That points to acb_mat.inv's amplification of small differences
in B as the cause of the spread #381 could not explain (#184's and #196's B were not rerun here).

A limitation of the planted test: dropping only the Neumann tail (X_0 = I instead of I +- eps) is not seen by the
vertices of A +- 2^-e for e = 16 to 34 (delta 2e-6 to 0.52; noeps.py and noeps.log, 40 vertices each), since three steps
of X <- I + E X already contain them. The eps step rests on the argument in inv_precond's docstring, not on a control.

mutations_M.json: the run's copy of lemmas_M_runs/mutations_M.json (its M = 5 commands hold this clone's absolute
path, so the repository's file was left as it was).

step5/: step 5's lemma 6a steps at M = 3 and 5 and their readers rerun by `step5_run.py` on main ecf4904e, with their
comparison to `I1159-mm5/step5-MC` (rho_6a 0.0341 and 0.0790 on B equal in value to the stored ones; step5/README.md).
