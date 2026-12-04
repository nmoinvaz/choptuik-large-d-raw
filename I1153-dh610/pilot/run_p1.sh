#!/usr/bin/env bash
# #1153 P1 on dh610: the tilted-chart Newton solve at M 320 and M 384, then the nochart control at M 320, one after the
# other. Each runs 10 threads at nice 10 as its own systemd unit with a 6 h cap. Run as: systemd-run --user --unit=i1153p1 bash run_p1.sh
set -u
RAW=$HOME/Source/choptuik-large-d-raw/I1153-dh610/pilot
IN=$HOME/scratch1153   # the two converged x-chart states of I945-win2/leg/states (blobs c23b9cb3, ac964813)
run() {
  u=$1; shift
  systemd-run --user --wait --collect --unit="$u" -p RuntimeMaxSec=21600 bash -lc \
    "cd ~/Source/choptuik-1153/hp && source ~/Source/venv-1153/bin/activate && nice -n 10 python3 i1153/pilot.py $* --threads 10 > $RAW/$u.out 2>&1; echo \$? > $RAW/$u.rc"
}
run i1153p1-m320 $IN/lowD343_D3.043150_M320.npz $RAW
run i1153p1-m384 $IN/lowD343_D3.043150_M384.npz $RAW
run i1153p1-ctl $IN/lowD343_D3.043150_M320.npz $RAW --mutate=nochart
