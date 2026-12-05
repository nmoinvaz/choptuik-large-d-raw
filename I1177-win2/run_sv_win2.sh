#!/bin/bash
# #1177 rerun on win2: hp/i1087/sv.py (blob c9cf9248, the pilot's) at kfreeze 3 on a point's final state (the tail's last release)
#     run_sv_win2.sh D THREADS
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
D=$1; T=$2
R=/c/Users/nathan/Source/raw-i1177-win2/I1177-win2/rerun
P=$R/D$D
HP=D:/choptuik-i1177/hp
export SITE=C:/Users/nathan/Source/site_d100k PY=C:/Users/nathan/Source/venv-i1177/Scripts/python.exe
KMAX=$(ls $P/tail/release_ls_h*_D*.npz | grep -v _step | sed 's/.*release_ls_h\([0-9]*\)_.*/\1/' | sort -n | tail -1)
STATE=$(ls $P/tail/release_ls_h${KMAX}_D*.npz | grep -v _step)
mkdir -p $P/sv
[ "$(git hash-object $HP/i1087/sv.py | cut -c1-8)" = "c9cf9248" ] || { echo "sv.py is not blob c9cf9248" >> $P/sv/sv_kf3.log; exit 9; }
[ "$(git -C $HP rev-parse HEAD)" = "d40a9c628cf0452542aed296dccfcdd7d27f6497" ] || { echo "HP not at d40a9c62" >> $P/sv/sv_kf3.log; exit 9; }
cd $HP || exit 1
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE PYTHONDONTWRITEBYTECODE=1
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC D $D threads $T state $STATE sv.py c9cf9248 HP d40a9c62 (+ ks_gate 3b3bfc60), SITE $SITE" >> $P/sv/sv_kf3.log
nice -n 10 timeout 8h $PY -u i1087/sv.py $STATE --threads $T --w 6 --iters 16 --csv $P/sv/sv_kf3.csv --kfreeze 3 >> $P/sv/sv_kf3.log 2>&1
echo "job rc $? $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $P/sv/sv_kf3.log
exit
}
