#!/bin/bash
# #1153 (t5, 2026-12-10): jac_diag --w 4 at the M 384 seeds at 3.016, then 3.018 if 3.016 is done by 07:30 UTC. Stop by 08:00 UTC.
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3/m384b
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b/hp
run() {  # D4 (3.0160) tag-dir
  caffeinate -is nice -n 10 python i1153/jac_diag.py $F/seeds/seed384_from320_D$1.npz $F/diag$2 --tag diag384w4 --threads 8 --gmres 0 --w 4 >> $F/diag$2/run.log 2>&1
  echo "rc $?" > $F/diag$2/run.exit
}
run 3.0160 3016
if [ "$(date -u +%H%M)" -lt 0730 ]; then run 3.0180 3018; else echo "3.016 done after 07:30 UTC: 3.018 not started" > $F/diag3018/skipped.txt; fi
