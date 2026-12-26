#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-1326rt3/low
for t in "9.4 s3_D9.4_M41_J640" "10 s3_D10_M41_J540" "10.7 s3_D10.7_M41_J640" "11.4 s3_D11.4_M41_J330" "12 s3_D12_M41_J330" "12.5263 s3_D12.5263_M41_J290"; do
  set -- $t; D=$1; f=$2
  $PY ../work2/txt2npz2.py $f.txt $D ser_$D.npz > ser_$D.log 2>&1
  $PY mklike2.py ../work2/like_13.1111.npz $D like_$D.npz
  nice -n 14 $PY cv/series_to_grid.py make ser_$D.npz like_$D.npz g128_$D.npz --M=128 > g128_$D.log 2>&1; r1=$?
  $PY ../work2/s2a.py g128_$D.npz A128_$D.npz > s2a128_$D.log 2>&1
  ( time nice -n 14 $PY /home/nathan/Source/choptuik-1326rt3/solver/rt/rt_shoot_map.py A128_$D.npz m96_$D.rts --M=96 --nodes=0.07,0.2,0.3,0.4,0.5,0.6,0.8 ) > map128_$D.log 2>&1
  echo "$D grid $r1 map $?" >> conv128.status
done
echo done >> conv128.status
