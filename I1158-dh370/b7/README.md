# I1158-dh370/b7: the b7 chain, `lemma6a_M3_cert` and the `start_cover_M3_1e-9` N regenerated at main, with controls

Machine: dh370-fedora (Fedora, i7-8700, one process per run, `nice -n 10`, `OPENBLAS_NUM_THREADS=1`). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158

Code under test: `wip/i1158-b7`, from origin/main 983dd23b. Python 3.14.10, numpy 2.5.4, python-flint 0.9.0. Run 2026-12-04 (UTC).

- `chain/`: item 1. `run_b7.sh` runs `b7_adjoint.py box`, `b7_adjoint.py adjoint`, `b7_ift.py` (d0 = 1e7, `--mutate=JD`, d0 = 0 and 1e6);
  `run_b7.out` ends `done bad=0 seconds=195`. The nine outputs are the files committed under `solver/proof`.
- `det/`: the chain is deterministic. `adj_1`, `adj_2` are two more adjoint runs on the new box (leaves identical to `chain/b7_adjoint.json`);
  `adj_storedbox` is the adjoint on the stored `box_stored.json` (the audit's unit read this one: 32 of 33 leaves equal to the new one).
- `ctl1/`: item 1 controls. `run_ctl1.sh` runs the point check (PASS), the transpose mutation (`b7_adjoint_mutT.log`,
  `b7_adjoint_point_mutT.json`, check FAIL with relative excess 5.56, caught) and the JD mutation; `b7_checks.log` equals the stored
  `solver/proof/b7_checks.log` to 150 columns. `check_numbers_oldtext.log`: the new `b7_chain` check with `proof/B_chain.md` as at 983dd23b, 3 of 13 FAIL, exit 1. `b7_adjoint_mutT.log` differs from the stored one in radii only (not committed: not in the row).
- `item2/`: `run_item2.sh`, `item2.out`; `lemma6a_M3_cert.log`/`.json` (rho_6a 4.121e-02, 324 s), `lemma6a_M3_cert_B.json` (the saved B, not committed
  to the main repository); `ctl_partial.log` (`--mutate=partial`, caught) and `ctl_coords.log` (`--mutate=coords`, exit 2, rho_6a 1.058).
- `item3/`: why `start_cover_M3_1e-9` moved from N 94 to N 95. `A_M_box_M3_1e-9_550b8a4f.json` is the stored box (about `A_M_refine_M3_a`),
  `A_M_box_M3_1e-9_8e35789a.json` the one step 5 regenerated (about `A_M_refine_M3_c`). `mags.py` prints the terms |d_j| R^j near the optimal truncation.
  `old_oldbox`, `old_newbox`, `main_oldbox`, `main_newbox`: `start_cover_M2.py` of 589e5a81 and of main on each box (the 2 x 2 table).
  `boxa/` and `run_boxa.sh`: main's code on a fresh box about `refine_M3_a`; `sca/`: `start_cover_M2.py` on it, without and with `--rerun`.
