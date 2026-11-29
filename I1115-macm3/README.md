# I1115-macm3: the double-double refinement test R3, the kappa series R4's refinements, and R2's Beyn (k_c 127, D 23)

Machine: macm3 (MacBook Air M3). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1115
Design and pass criteria: `matter/ELL_EIG.md` on branch `wip/i1115-eig` (criteria committed before the data they judge).
Venv `venv-macm3-1058b` (ellrs neon), nice 10, caffeinate, one thread per job, each job capped by a perl alarm.

## in/

Inputs by `git show origin/main:PATH`, blobs checked (`git hash-object --no-filters`): R2
`sol_l1kc127k035w2_D23.0000.npy` 25ba3a91 with `l1kc127k035w2.jsonl` 9111bfca; chord035
`sol_chord035_D23.0000.npy` 205b6a90 with its `.map.json` 3bed6d4d; R0 `sol_l1kc127k070w2_D23.0000.npy` 90d3e655
with `l1kc127k070w2.jsonl` d1a3a641; R1 `sol_l1kc127k050m3_D23.0000.npy` 0124dbd2 with `l1kc127k050m3.jsonl` 944a8179;
K25 (#1101's mm5 kappa 0.25 state, "R3" there) `sol_l1kc127k025mm5_D23.0000.npy` a6360ccc with
`l1kc127k025mm5.jsonl` 19848ea0. The SVD is #1110's `svd_r0.npz` (R0's, local on macm3, 1.1 GB, not here).

## r3/ (R3)

`r3.sh` (code 26ea5519; roots from d3a24344, the root path unchanged): `ell_eig_refine.py refine` of R2 and chord035
on `svd_r0`'s strong band with the double-double residual, then `i1101_weakdir.py root` (Rust block 12, tol 1e-6,
bracket (0.03, 0.17)) at the refined state (it 1) and one step later (it 2). Iterates `r2ref_itK.npy`, `chref_itK.npy`
with `.map.json` (which `root` reads) and `_hist.json`; `refine_*.log`; `bands_*.log`
(`ell_eig_refine.py bands`, the difference by band). The root logs and records are added when the roots end.

`r3_killed_2137/`, `r3_killed_2200/`: two launches that died when the `hc exec` that started them returned
(SIGHUP, exit 129); the run then went to an hc terminal (`hc run --bg --outlive-parent`), 22:00:48 UTC.

## r4/ (R4's refinements)

`r4a.sh` (code d3a24344): R0, R1 and K25 refined as R3 did (`r0ref`, `r1ref`, `k25ref`; refined state it 1, one
more step it 2). Their roots run on the laptop (`I1115-win/`), before R3's verdict; they are used only if R3
passes. `r4_unused.sh` is the first driver, not run.

## r2/ (R2)

`r2.sh`: Beyn on the node-11 family of R2 from #1111 stage 2's block caches. The unlifted run was stopped at
22:41:02 UTC while polishing (its log has the line), to give its thread to `r4a.sh`; the result above that line is
the answer (573 of 638 values below 1e-4 sigma_max, rank 16 of 16).

## r5/ (R5) and the close-out (2026-11-29)

`r5.sh` (code 638147a2) gave R2 and chord035 (R3's it 1) each its own complex-step Jacobian and SVD (kept local on
macm3 in `~/Source/I1115-macm3-local/`, sha256 in `r5/local_files.sha256`). It refined each again on that SVD
(`r5/refine_*.log`) and started their roots. `r5b.sh` started the roots after part 1, on t5's word (5 threads).

The root logs here end at 06:19 UTC, the last push from macm3. macm3 became unreachable between 06:20 and 06:50 UTC
while the R5 roots ran. #1115 was closed out on their robust brackets: R2-own (0.08479815, 0.09660678) and
chord035-own (0.07689951, 0.08379901), at least 9.99e-4 apart. chord035's R3 extra-step root
(`r3/root_ch_more_wide.log`) was stopped at 06:19 UTC on t5's word, under memory pressure (three roots at about
4.7 GB each), with its robust bracket (0.0475, 0.0650).
