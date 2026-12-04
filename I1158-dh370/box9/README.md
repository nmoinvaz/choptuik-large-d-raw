# I1158-dh370/box9: the h = 1e-9 box of M = 3 regenerated about refine_M3_a, and the runs on it

Machine: dh370-fedora (Fedora, i7-8700, one process per run, `nice -n 10`, `OPENBLAS_NUM_THREADS=1`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158

Code under test: `wip/i1158-box9` at 7014f7ec (origin/main 021cae0a plus the `c1_box` refine argument), run from a `git archive` of that commit
by `step5_run.py`. Python 3.14.10, numpy 2.5.4, python-flint 0.9.0, FLINT 3.6.0. Run 2026-12-04 (UTC).

- `data/`, `logs/A_M_box_M3_1e-9.log`, `exits.tsv`, `step_logs/`: stage 2 of `step5_run.py --only=c1box_1e-9,c1exp_M3_1e-9`
  (the box about `A_M_refine_M3_a`, 589 s, and its lemma-6a export; both exit 0). These are the files committed under `solver/proof`.
- `logs/`: the runs on that box, from `solver/proof` of the work copy, with `$B = data/A_M_box_M3_1e-9.json` and
  `SUB = 9.697737297875248e-12,1e-16` (the box's own largest passing outer half-width, printed by the first run):
  - `A_M_krawczyk_M3_1e-9.log`: `certify_M.py krawczyk --box=$B --best --shrink`, exit 0.
  - `A_M_controls_M3_1e-9.log`: `certify_M.py controls --box=$B --sub=$SUB`, exit 1 (C6 UNEXPECTED, as in the stored log).
  - `A_M_hier_M3_1e-9.log`: `certify_M.py krawczyk --box=$B --sub=$SUB --hier`, exit 1 (hier check (a) False, as in the stored log).
  - `A_M_hier_M3_1e-9_mutate.log`: the same with `--mutate=hier`, exit 1 (the check fails, as it must).
  - `A_M_recheck_M3_1e-9.log`: `certify_M_recheck.py $B --sub=$SUB`, exit 0.
  - `start_cover_M3_1e-9.log`: `start_cover_M2.py --box=$B --rerun`, exit 0: N 94, COVERED by `[data 5pi/16 h=1e-6]`, RERUN PASS.
  - `whole_box_krawczyk_M3_1e-9.log`: `certify_M.py krawczyk --box=$B` on the whole box, exit 1: outer margins +0.946, +0.971, inner -87.7, -87.8.
  - `ctl_start_cover_about_c.log`: control, `start_cover_M2.py` on the box about `A_M_refine_M3_c`
    (`../b7/item3/A_M_box_M3_1e-9_8e35789a.json`): N 95, NOT COVERED, exit 1.
- `logs_oldsub/`: controls, hier, hier mutation and recheck at `SUB = 1.077526366430583e-11,1e-16` (the largest passing half-width of the box
  about `_c`, which `be79d732` stored): K(X) in int X is False on the box about `_a`, exit 1 each. Not used.
- `clean_loadB.log`: the clean `lemma6_jump_M.py --load-B` run on the 1e-10 box that gives the `coords` control its baseline
  (rho_6a 4.121e-02, exit 0).
- `scripts/`: `run_box9.sh` (step 5 box and export, then the first run of each log; its `SUB` is the old one), `run_sub.sh` (the four at the box's own
  `SUB`), their outputs and the elapsed seconds.
