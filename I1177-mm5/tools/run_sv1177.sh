#!/bin/bash
# #1177 (copy of I1087-mm5 run_sv.sh, R and an optional STATE): hp/i1087/sv.py on a full solve's final state (the tail's last release), into I1087-mm5/D<D>/sv/ (log sv.log, csv sv.csv)
#     [SUF=_kf3] run_sv.sh D THREADS [extra sv.py options]   (SUF names the log and csv: sv$SUF.log, sv$SUF.csv)
{
D=$1; T=$2; shift 2; SUF=${SUF:-}
R=$HOME/Source/raw-i1177/I1177-mm5
P=$R/D$D
HP=$HOME/Source/choptuik-1087/hp
KMAX=$(ls $P/tail/release_ls_h*_D*.npz 2>/dev/null | grep -v _step | sed "s/.*release_ls_h\([0-9]*\)_.*/\1/" | sort -n | tail -1)
STATE=${STATE:-$(ls $P/tail/release_ls_h${KMAX}_D*.npz | grep -v _step)}
mkdir -p $P/sv
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$HOME/Source/fastmul7-site
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC D $D threads $T state $STATE sv.py $(git hash-object i1087/sv.py | cut -c1-8) HP $(git rev-parse --short=8 HEAD)" >> $P/sv/sv$SUF.log
nice -n 10 timeout 8h $HOME/venv-314/bin/python -u i1087/sv.py $STATE --threads $T --w 6 --iters 16 --csv $P/sv/sv$SUF.csv "$@" >> $P/sv/sv$SUF.log 2>&1
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $P/sv/sv$SUF.log
exit
}
