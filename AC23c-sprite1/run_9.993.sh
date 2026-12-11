cd ~/wac23c/solver/harmony/brownian
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 10 python3 ks_arc.py atD ~/outac23c/step1/grid_snapshot5.jsonl ~/outac23c/atD_p2.jsonl 9.993@31.7@220
cat ~/outac23c/atD_stored_9.75.jsonl ~/outac23c/atD_p2.jsonl > ~/outac23c/atD_all_snapshot3.jsonl
nice -n 10 python3 ks_eig_scan.py ~/outac23c/atD_all_snapshot3.jsonl ~/outac23c/eig2 9.993
