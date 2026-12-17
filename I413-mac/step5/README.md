# I413-mac/step5: step 5 reruns of lemma 6a's certificate steps at M = 3 and 5 with inv_precond (#413)

Machine: the coordinator's MacBook Air (Apple M5, fanless, shared with other work). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/413 (step 5 of #1159)

Commit under test: ecf4904e135fe1b456e91698793a4de9314d8f55 (an archive: `git archive`, so the tree is clean). 3.14.7 macOS-27.0.1-arm64-arm-64bit-Mach-O numpy 2.5.4 python-flint 0.9.0 FLINT 3.6.0.
`fixed_point_M.py` sha256 prefix: 1f1945fa8089f4b1.
Run by `step5_run.py`; outputs are under the repository's own relative paths (data/, lemmas_M_runs/, lemma6b1_runs*/, logs/), exits.tsv has every step's exit status, step_logs/ its output.

## What ran

`step5_run.py --jobs=1 --with-deps`, one process at a time at nice 10, in three calls (the commands are the
inventory's; each step's log holds its command line):

1. stage 2 `--only=jump_M3,jump_M3_partial,jump_M3_coords,sc_lemmas_M3,sets_M3`, which with its dependencies also
   reran `c1box_1e-10`, `c1exp_M3`, `c1in_M3` and `cover_M3_ray` (lemma 6a(3)'s input regenerated from scratch);
2. stage 3 `--only=jump_M5,jump_M5_partial,jump_M5_coords,jump_M5_swap,sc_lemmas_M5 --rawrepo=<raw clone>`;
3. stage 2 `--only=mutations_M_all`.

Not rerun: `m5_chart`, `box_M5_1e-10` (about 33 min on mm5, hours on this machine under its load), `kr_M5_sub`,
`exp6a_M5_sub` and `cover_M3_row0`-`row11`. Their outputs are the repository's stored files at ecf4904e (each checked
equal to `git show ecf4904e:solver/proof/<file>` before use), given to `step5_run.py` as finished steps (its resume)
through rows in exits.tsv. Those rows are kept apart in `seeded.tsv`, and the seeded files are not in this folder, so
exits.tsv lists only the steps that ran here. So lemma 6a(5) ran on the stored export `data/A_M2_6a_M5_sub1e-18.json`.

## Results

15 of 15 steps exit as expected (exits.tsv). Against the stored step 5 run, `I1159-mm5/step5-MC` (raw 3f4e3a91e,
ce1f499f, acb_mat.inv), with `step5_compare.py compare` (checks/compare_stage2.txt, compare_stage3.txt):

- Bit-equal: `data/A_M_box_M3_1e-10.json`, `A_M_6a_M3_1e-10.json`, `A_M_6a_M3_1e-10_in.json`,
  `logs/A_M_box_M3_1e-10.log` and `lemma6b1_runs_M3_cert/ray.json` (no leaf or line differs, here or from the
  repository's files), and the step logs of `jump_M5_swap` and `sc_lemmas_M5`.
- `lemma6a_M{3,5}_cert.json`: 10 leaves differ, all expected: rho6a, H_max and Gslow_inv_max change, and rho6a_ball
  (#381) and Gslow_inv, precond_delta, Gslow_inv_rad, Gslow_inv_rad_acb_mat_inv and Gslow_inv_overlap (#413) are new.
  Lambda, steps, x_box, x, lohner_order and the rest are equal. rho_6a: M = 3 0.04121056093 -> 0.03405363788, M = 5
  0.2105055979 -> 0.07900219374; max |G_slow^-1| 1.619 -> 1.585 and 5.237 -> 1.538; max |H| 11.57 -> 11.18 and
  64.71 -> 10.26.
- `lemma6a_M{3,5}_cert_B.json`: the format is now exact decimals (#381), so every string differs. In value the B are
  the stored ones: written with the encoder of ce1f499f (midpoints to 87 digits, radii to 25, at 256 bits), all 364
  and 760 real balls give the stored strings (`checks/cmp_B.py`, cmp_B_M3.txt, cmp_B_M5.txt). Its controls fail as
  they must (exit 1): the stored M = 3 B with one midpoint's 81st character moved by one (B[4][7], real part), and with
  one radius's last digit moved by one (X[2], imaginary part). `lemma6_jump_M.py --reload-check` on each new B: its
  exact copy gives back every ball (exit 0), and `--mutate=plain` is caught (exit 0).
- `jump_M3_coords` exits 0 (rho_6a 0.928) against 2 (1.058): the inventory's expectation since #413. `jump_M5_coords`
  still exits 2 (1.715, against 3.220).
- Step logs: the new lines of #381 (B reload stats) and #413 (G_slow^-1's enclosure), and the changed bounds.
  `sc_lemmas_M3` reads the regenerated JSON (rho_6a 0.0341 in its line [3]).
- `mutations_M.json`: 32 verdicts, all as expected. Against the repository's file at ecf4904e only the pilot's
  `jump_partial_M3` and `jump_coords_M3` tails differ (the B reload line; coords rho_6a 0.8711 -> 0.8663). The 11
  entries step5-MC lacks are the controls added since (#381, #413).

Times: c1box_1e-10 733 s, jump_M3 195 s, jump_M5 668 s, jump_M5_swap 390 s, mutations_M_all 533 s.
