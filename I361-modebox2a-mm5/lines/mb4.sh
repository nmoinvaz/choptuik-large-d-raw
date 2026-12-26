#!/bin/bash
# box 2 in two halves of e, tight center (nk/box2p), the fields' path sums taken until q^(n+1) < 1e-16
cd /Users/nathan/Source/out-361/mb4 || exit 1; P=/Users/nathan/Source/venv-1128m/bin/python; N=/Users/nathan/Source/out-361/nk; export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; date -u > mb4.rc
half(){ # NAME LO HI
  nice -n 10 $P sub_box.py 1/2000 13/10000 9 $N/box2p 60 31 $2 $3 $N/box2$1 > sub_$1.log 2>&1; rc=$?; echo "sub $1 rc $rc" >> mb4.rc; [ $rc = 0 ] || return
  nice -n 10 $P mode_box.py fields $2 $3 9 $N/box2$1 60 31 f2$1.npz --radius=2e-14 --Kf=16 --Ny=12 --dN=80 --rho=41/1024 --Jc=130 --Mc=71 --M2=101 --procs=4 > f2$1.log 2>&1; rc=$?; echo "fields $1 rc $rc" >> mb4.rc; [ $rc = 0 ] || return
  for m in ok half energy; do a=""; [ $m = ok ] || a="--mutate=$m"; ( nice -n 10 $P mode_box.py check f2$1.npz 30 17 $a > c2$1_$m.log 2>&1; echo "check $1 $m rc $?" >> mb4.rc ) & done
  for r in -0.1 1.5; do ( nice -n 10 $P mode_box.py sides f2$1.npz 60 31 --re=$r > sides2$1_$r.log 2>&1; echo "sides $1 $r rc $?" >> mb4.rc ) & done; wait
  nice -n 10 $P -u mode_box.py run f2$1.npz 60 31 --re=-0.1 --from=3.70 --to=3.72 --r=0.01 --rmax=0.13 --one=1 --M2=91 --dm=26 --procs=4 --out=pilot_$1.jsonl > pilot_$1.log 2>&1; echo "pilot $1 rc $?" >> mb4.rc
}
nice -n 10 $P sub_box.py 1/2000 13/10000 9 $N/box2p 60 31 1/2000 9/10000 /Users/nathan/Source/out-361/mb4/subm --mutate=shift > subm.log 2>&1; echo "sub shifted rc $? (1 expected)" >> mb4.rc
half a 1/2000 9/10000 & half b 9/10000 13/10000 & wait; echo "mb4 end" >> mb4.rc
