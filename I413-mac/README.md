# I413-mac: lemma 6a(5)'s rho_6a with a preconditioned enclosure of G_slow^-1

Machine: the coordinator's MacBook Air (Apple M5, fanless, shared with other work); one process at a time, nice 10,
one thread. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/413. Code: choptuik-large-d branch
wip/i413-precond-inv (c1e68efb: the preconditioned inverse; 57c9bad1: the Bscale mutation; 04bb658b: mutations_M.py).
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

(after the runs)
