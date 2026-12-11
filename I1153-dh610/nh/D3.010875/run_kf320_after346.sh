#!/bin/bash
# #1153 (t5, 11 Dec 17:30 UTC): kf 320 at M 384 starts when the kf 346 pilot has ended or been stopped at 19:30 UTC. systemd-run --user --unit=i1153kf320 bash $PWD/run_kf320_after346.sh
while pgrep -f "i1153/pilot.py.*kfp_M384_kf346" > /dev/null; do sleep 20; done
exec bash $HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/D3.010875/run_kf.sh 320
