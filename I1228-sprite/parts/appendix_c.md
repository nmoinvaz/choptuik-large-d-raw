## Appendix C: every number, its file and its command

Shell prefix used below: `E='HP_DIR=$HOME/w1228/hp OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1'`, then `cd ~/out1228/work && env $E nice -n 10 ~/venv/bin/python -I ~/out1228/scripts/<script> <args>`; paths are under `~/out1228`; stdout copies of each run are `~/out1228/<name>.stdout`.
Timestamps of the runs: 2026-12-05 20:47 to 22:20 UTC (`date -u`).

| result in this report | file | command (script and arguments) |
|---|---|---|
| C1 reproduction; Delta_inf, max abs r/sigma, 49 c | `step1/K48.out`, `K48.json`, `compare_C1.txt` | `D_READER=exact final_a7.py --tilted ~/raw1228/I1206-mac/step1/tilted_points_a7.csv --data-commit b540c8c9e --ns -18.2 --K 48 --out ~/out1228/step1/K48.json`; `compare_c1.py step1/K48.out step1/K48.json ~/raw1228/I1206-mac/final/final_K48.out ~/raw1228/I1206-mac/final/formula_cut_refit_ns-18.2_K48_a7.json` |
| C1 controls | `step1/K48_float.out`, `compare_C1a_control.txt`, `compare_C1b_control.txt` | the same with `D_READER=float`; `compare_c1.py` against the K 56 files of `I1206-mac/final` |
| E0, step 2 tables, step 3 misses, `grid.csv` | `step2/step2.out`, `step2.json`, `grid.csv` | `step2.py ~/out1228/step2` (39 s plus 33 s loading) |
| step 3 table with ratios | `step2/step3_table.md` | `~/venv/bin/python -I scripts/step3_table.py step2/step2.json` |
| conditioning, rows moved by the new rows, coefficient noise | `step2/diag2.out`, `diag2b.out` | `diag2.py`, `diag2b.py` |
| rows between D 40 and 700 | `step2/rows_40_700.txt` | `rows_near_gap.py` |
| the solve at 512 bits, radius audit | `step2/diag_k48_bits.out`, `diag_solve512.out`, `audit_radius.out` | `diag_k48_bits.py`, `diag_solve512.py`, `audit_radius.py` |
| K 64 | `step2/k64.out` | `k64.py` |
| candidates | `step4/candidates.txt` | listing of `~/raw1228/T138-win2/{pilot,chain,chain_o}/anm_pin3_D*.npz` and `git -C ~/raw1228 ls-tree -r HEAD T81` |
| run 1 (greedy on J, P/Q/M, A and B, C4a/b/c/m, C4v) | `step4/step4_A.out`, `step4_B.out`, `step4_B_stored.out`, `step4_B_chain.out` (+ `.json`) | `[CANDS=stored\|chain] step4.py ~/out1228/step4 A\|B` |
| one added row (table) | `step4/single_add_all_B_stored.csv`, `single_add_all_A_stored.csv` | `CANDS=stored step4f.py ~/out1228/step4 B\|A` |
| greedy and exchange on L6 | `step4/step4b_B_stored_P.out`, `_Q.out` | `CANDS=stored VARIANTS=P\|Q step4b.py ~/out1228/step4 B` (killed) |
| exhaustive, P (and Q, M as far as it ran) | `step4/step4c_B_stored.out`, `step4c_A_stored.out` | `CANDS=stored step4c.py ~/out1228/step4 B\|A` (killed during the 5-sets of P) |
| robust sets, pair 1 (stored, chain, chain100; A) | `step4/step4d_B_stored.out`, `step4d_B_chain.out`, `step4d_B_chain100.out`, `step4d_A_stored.out` | `CANDS=stored\|chain\|chain100 step4d.py ~/out1228/step4 B` (A: `step4d.py ... A`) |
| robust sets, pair 2 (K 56 / K 64) | `step4/step4d64_B_stored.out` | `CANDS=stored step4d64.py ~/out1228/step4 B` |
| pool of 26 states, both pairs | `step4/step4j_B_stored.json`, `step4j64_B_stored.json`, `both_pairs.txt`, `both_pairs_chain_only.txt` | `SETS_FILE=~/out1228/work/sets_pool.json CANDS=stored step4j.py ~/out1228/step4 B` (and `step4j64.py`); the two `.txt` are the printed analyses of the two JSON files (inline python in the session; the numbers are reproducible from the JSON) |
| named sets, leave-one-out, order inside a set | `~/out1228/step4e_B.stdout`, `step4e_A.stdout` (first set list); `step4e_final_B.stdout`, `step4e64_final_B.stdout` (nested recommended order); `step4e_Pbest_B.stdout`, `step4e64_Pbest_B.stdout` (the P-only best sets); `step4/step4e64_B_stored.out` | `SETS='{...}' CANDS=stored step4e.py ~/out1228/step4 B\|A` (`step4e64.py` for pair 2); the `.out` in `step4/` was overwritten by the second run, the stdout copies keep both |
| best fifth row | `step4/step4h_B_stored.out` | `SETS='{...}' CANDS=stored step4h.py ~/out1228/step4 B` |
| formal sigma after the sets | `step4/step4g_B_stored.out` | `SETS='{...}' CANDS=stored step4g.py ~/out1228/step4 B` |
| issue and the two #1206 comments | `issue.json`, `c_7444272525.json`, `c_7444736750.json` | `curl -s https://api.github.com/repos/nmoinvaz/choptuik-large-d/issues/1228` (and the two `issues/comments/<id>`): 3 API calls |

Inputs: the four rows `~/raw1228/I1177-win2/below216_records/D{150.0,187.5,196.0,206.0}/record/direct_s.jsonl` (`Delta`, `err_sum`; exact decimal strings as D); the A7 table rows `git show b540c8c9e:hp/data/delta_all.csv`, `delta_dd.csv`, `delta_dd_lowD.csv` (loaded by `formula_cut_refit.load_rows`); `~/raw1228/I1206-mac/step1/tilted_points_a7.csv`.
Every D is read as its exact decimal string (`formula_cut_refit.dexact`, 1024-bit midpoint of the string), never `float(D)`; the synthetic and grid D are strings too (`"72.8"`, `"92.0"`).

Controls, how to rerun them: C1a is the C1 command with `D_READER=float` (output `step1/K48_float.*`); C1b is `compare_c1.py` with the K 56 files as reference; E0m is part of `step2.py` (its "checks" lines in `step2/step2.out`); C4a, C4m and C4w (with its sign-flip control) are part of `step4.py`, `step4c.py`, `step4d.py` and print in their "checks" line;
the radius guard of `fitlib.py` is exercised by `diag_solve512.py` (the 512-bit K 48 system). `scripts/fitlib_v1.py` and `scripts/step4_v1_all.py` are the versions the first runs used.
