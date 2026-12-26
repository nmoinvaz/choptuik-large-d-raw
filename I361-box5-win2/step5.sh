#!/bin/bash
# step5.sh N: after the last sample of the box [1/198, 1/173]. The join and both controls, the record, the cover with range 4 at e = 1/198 and its
# control, and Delta against the stored rows. Prints each rc; exit 0 only if every one is the expected one.
set -u
N=$1
OUT=D:/choptuik-361box5-out
BOX=$OUT/box5
L=$OUT/logs
PY=/c/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
BOX4=D:/choptuik-361box4-out/box4
CMP=D:/choptuik-361box4/solver/inner_conv/nk_box_compare.py
OPTS="--Jc=130 --Mc=71 --M2=161 --dN=170 --d1=28 --rho=41/1024"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $OUT/code || exit 9
bad=0

run() {  # name expected command...
    local name=$1 want=$2
    shift 2
    "$PY" -B "$@" > $L/$name.log 2>&1
    local rc=$?
    echo "rc $name $rc (expected $want)"
    tail -1 $L/$name.log
    echo "exit $rc" > $L/$name.rc
    [ $rc -eq $want ] || bad=1
}

for m in center inverse0; do
    for ((i = 1; i < N - 1; i++)); do cp $BOX/s${N}_$i.npz $BOX/s${N}_$i$m.npz; done
done
JOIN="nk_box.py join 1/198 1/173 10 $BOX 76 31 $N $OPTS"
run box5-join 0 $JOIN
run box5-join-center 1 $JOIN --mutate=center
run box5-join-inverse0 1 $JOIN --mutate=inverse0
REC="nk_box_record.py 5 $BOX $N $L/box5-join.log --center=$L/box5-join-center.log --inverse0=$L/box5-join-inverse0.log --code=$OUT/code --Jc=130 --Mc=71 --M2=161 --dN=170 --d1=28"
run box5-record 0 $REC
COVER="nk_box_join.py data/nk_box4.json $BOX4/poly.json data/nk_box5.json $BOX/poly.json"
run box45-cover 0 $COVER
run box45-cover-shift 1 $COVER --mutate=shift
run box5-compare 0 $CMP $OUT/code/data/nk_box5.json
run box5-compare-shift 1 $CMP $OUT/code/data/nk_box5.json --mutate=shift
echo "step5: $([ $bad -eq 0 ] && echo 'every rc as expected' || echo 'AN RC IS NOT AS EXPECTED')"
# the runner ends a minute later, after it has written this job's rc
nohup sh -c "sleep 60; touch $OUT/queue/stop" > /dev/null 2>&1 &
exit $bad
