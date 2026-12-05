#!/bin/bash
# #1220, third test: the tail (resample to M 48, h13 re-converge, h15..KMAX) and the k* stage from the h13 state of a STOP_AFTER=rls13 run.
# It runs the tail lines of the pinned ladder_point2.sh as they are (sed from the line "HT=$H" to its final "exit", the file's blob checked), with the
# variables that file sets above them. usage: ladder_tail_1220.sh D KC THREADS OUT [MT 48] [KMAX 23]   (OUT holds rls13/release_ls_h13_D<D>.npz; env HP SITE PY COMMIT as run_point_deg.sh)
{
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
D=$1; KC=$2; T=$3; O=$4; MT=${5:-48}; KMAX=${6:-23}
RB=/c/Users/nathan/Source/i1177-run
TOOLS=$RB/tools_deg
HP=${HP:-D:/choptuik-i1177/hp}; SITE=${SITE:-C:/Users/nathan/Source/site_d100k}; PY=${PY:-C:/Users/nathan/Source/venv-i1177/Scripts/python.exe}; COMMIT=${COMMIT:-d40a9c62}
EXTRA=; IC=0
export PYTHONDONTWRITEBYTECODE=1
[ "$(git hash-object $TOOLS/ladder_point2.sh)" = "e2d55e36ff389906b11b9d207233919f7655d0fa" ] || { echo "ladder_point2.sh is not blob e2d55e36" >> $O/job.log; exit 9; }
[ "$(git hash-object $TOOLS/kstar_stage.sh)" = "bec1e8f0d732b3699c82a0455dbefa45acec5892" ] || { echo "kstar_stage.sh is not blob bec1e8f0" >> $O/job.log; exit 9; }
[ "$(git -C $HP rev-parse HEAD)" = "d40a9c628cf0452542aed296dccfcdd7d27f6497" ] || { echo "HP not at d40a9c62" >> $O/job.log; exit 9; }
DF=$($PY -c "print(f'{float($D):.4f}')")
H=$($PY -c "print(','.join(str(k) for k in range(15, $KMAX + 1, 2)))")
JB=$($PY -c "print(','.join(f'{k}:qq' for k in range(13, $KMAX + 1, 2)))")
R=$O/rls13/release_ls_h13_D$DF.npz
[ -s $R ] || { echo "no h13 state $R" >> $O/job.log; exit 4; }
mkdir -p $O/tail
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
echo "start tail continued $(date -u '+%Y-%m-%d %H:%M:%S') UTC, D $D, threads $T, MT $MT, KMAX $KMAX, from $R" >> $O/job.log
echo "tail from the h13 state of the earlier run, $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $O/run.log
cd $HP || exit 1
source <(sed -n '/^HT=\$H/,/^exit$/p' $TOOLS/ladder_point2.sh)
}
