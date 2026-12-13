#!/bin/bash
# chainA_rp2.sh : replaces chainA_rp.sh (killed before nh3109375c's call 8 ended): also accepts reason it_max with |F| below 1e-26, because
# call 7 cut by 16.8, so the floor rule cannot fire before the it_max cap and a run at |F| under tol would read converged False.
S=$HOME/Source; F=$S/raw-1274/I1153-mm5/frontier/D3.0109375c
D0=2.0793338098722525616665132685094832042112741796935
J=$F/nh3109375c_D3.010937_M320.json; ST=$F/nh3109375c_D3.010937_M320.npz
while ! grep -q '^job rc' $F/run.log; do sleep 20; done
ok=$($S/venv-1274/bin/python -I $S/i1274-scratch/chk_rp.py "$J" "$D0" "$ST")
echo "$(date -u '+%H:%M:%S') chainA_rp2 check: $ok" >> $F/probe_stop.txt
case "$ok" in
  yes*) NICE=10 bash $S/i1274-scratch/pj.sh $F/run_rp.out $ST $F --replan --replan_all --tol_step 1e-32 --hmax 0.05 --it_max 8 --tag nh3109375cf --tol 1e-26 --floor_cut 10 --threads 10 ;;
  *) echo "$(date -u '+%H:%M:%S') chainA_rp2: stop, the replan did not start ($ok)" >> $F/probe_stop.txt ;;
esac
