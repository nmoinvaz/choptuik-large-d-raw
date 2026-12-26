#!/bin/bash
# the reviewer's block columns, Y0 and window columns of solution 3's certificate, on the stored inverse
O=/d/choptuik-361nk3rev; K=C:/Users/nathan/Source/nk3-keep; C=D:/choptuik-361nk3-out/third_56.json; P=/c/Users/nathan/Source/venv-i1239/Scripts/python.exe
export OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_CORETYPE=Haswell PYTHONUNBUFFERED=1; cd $O || exit 1
one() { n=$1; shift; echo "$n start $(date -u +%H:%M)" >> run.rc; nice -n 5 "$P" "$@" > $n.log 2>&1; echo "$n rc $? $(date -u +%H:%M)" >> run.rc; }
date -u > run.rc
B="$C --blk=101,103,102 --akeep=$K"
one blk third_review_block.py $B --cols=60 --most=0.835882 --out=blk.json
one blk21 third_review_block.py $B --cols=60 --scale=2.1 --block=$K/block.npz --out=blk21.json
one ctl_most third_review_block.py $B --cols=6 --scale=2.1 --most=0.835882 --out=ctl_most.json
one ctl_A third_review_block.py $B --cols=6 --scale=2.1 --block=$K/block.npz --mutate=A --out=ctl_A.json
one y0 third_review.py y0 fres.npz $K/v.npz D:/choptuik-361nk3-out/third.json
one program third_review.py program $C D:/choptuik-361nk3rev/prog --v=$K/v.npz
one columns third_review.py columns $C D:/choptuik-361nk3rev/prog --which=big_v --v=$K/v.npz
echo "nk3rev end $(date -u +%H:%M)" >> run.rc
