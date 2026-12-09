# I1235-dh170: D 32000 handover to dh610 (written 2026-12-09 ~16:55 UTC)

The recipe is `run_far.sh` / `trueres_far.sh` of this folder, as run at D 20000 (result: D20000/result_1235.md). Its paths are dh170's; set them for dh610.

| item | value |
|---|---|
| start state | `I1098-dh610/ladder/D32000/tail/release_ls_h15_D32000.0000_step.npz`, git blob `cb2ee794755407977b6e17694f4e7bec8942fb95` (kfreeze 13, h15-h23 held, ks 32700; its z arrays equal those of `release_ls_h15_D32000.0000.npz` and `release_ls_h17_D32000.0000.npz`) |
| code | `wip/i1222` at `63076f180141dbd4e2b45ec8f985309350017621` (`form_s.py release_ls --nk_true_tol`, `form_s_nk.py trueres`), clean in `form_s.py` and `form_s_nk.py` |
| dh170's runtime | `choptuik-large-d-1058b/.venv` Python with `PYTHONPATH=~/Source/site_A170` (hpkernel 0.1.0, multidouble 5.1.0, python-flint 0.9.0, numpy 2.5.4, scipy 1.18.1); env `HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1` |
| command | `form_s.py release_ls <start> <outdir> --harm 15,17,19,21,23 --joint 1 --kmax 23 --jac qd --jac_by 15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk --nk_pc= --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads N --outer 1 --inner_chord 0 --step_est <s> --nk_long 1 --nk_central 0 --nk_step_tol 1e-12 --nk_max 25 --nk_cap_s 0 --nk_stall 0 --nk_true_tol 1e-30 --nk_judge_hexp 140 --nk_true_stall 3 --commit 63076f18` (`--nk_pc=` forms a new pc 23 at first use) |
| after the solve | `form_s_nk.py trueres <start> <outdir> --kf 23 --kmax 23 --threads N --hexp 140 --central 1 --items "At=<outdir>/step_final.npz,Atctl=<outdir>/step_final.npz@1.001" --also f210,c130` (the x1.001 control must read rho 1e-3) |
| judge control, before the run | `control_d10000.sh` (D 10000; needs I1222-dh170's R_seqt and R_At and `~/scratch1222/start/release_ls_h13_D10000.0000.npz`, blob d129c179af06) and `check_1235.py control` with its two mutations (exit 1) |
| pass rule | judged true rho at most 1e-20 on the central 2^-140 judge (`check_1235.py run <outdir>`); else "does not reach" with the last rho. Also quote the forward 2^-210 reading from `trueres` |
| compare | the record's pending of the dominant solve: D 32000 h21 -3.6767845e-26 (h17 -3.6765754e-26, h19 -3.6767253e-26, h23 -3.6767334e-26); h15 pending -8.494e-27 (kfreeze-15 solve, not recomputed); err 1.8e-25, err_tail 4.526e-26 |
| err arithmetic | reading (a): err_tail = h15 pending + joint dDelta + rem (2.478e-32); err_sum = err_resid + err_tail + the measured terms of the row's record (see `make_record_1235.py`, which does this for D 20000 and checks that it changes only those fields) |
| gates in `run_far.sh` | i1231-lift is dh170's unit (drop that line on dh610); the control gate reads `control/check.txt`; the 14 h cap is counted from `D32000/cap_start.txt`; the start blob prefix is the second argument (`cb2ee794`) |

## Cost and memory (measured at D 20000 on dh170, 8 threads, ks 20600)

| quantity | D 20000 measured | D 32000 model (linear in ks, x1.59) |
|---|---|---|
| pc 23 formation | 15913 s (4.4 h) | 25300 s (7.0 h) at 8 threads |
| GCR phase (9 products, 3 judges) | 6340 s | about 10100 s |
| `trueres` | 4400 s | about 7000 s |
| peak memory | 19.9 GiB (cgroup = RSS), in steps of about 3.7 GiB during the pc formation, 17 GiB through the GCR | 31.6 GiB on this model; dh610's own record peaked at 24.4 GiB cgroup, 20.7 GiB RSS at 6 threads over the first 3 h |

The model is good to a factor of 2. Put the job under a memory limit (`systemd-run --user -p MemoryMax=... -p MemorySwapMax=0`) so an overrun kills the job and not the machine. The `rss_kb` column of the sampler misses the spawn workers; read the cgroup columns.

## Result at D 20000 for orientation

Reaches (rho 3.7e-38 in 9 products), converged dDelta +1.4022889772e-25 against the recorded -1.8606329e-26. The first GCR product (res 5e-2) was already +1.339e-25.
