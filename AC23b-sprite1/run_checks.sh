#!/bin/zsh
# planted checks (a), (c), (d) of ks_det.py; one log per command, exit code recorded
source ~/venv/bin/activate
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wac23b/solver/harmony/brownian
O=~/outac23b/tables; C=~/outac23b/checks
run() { name=$1; shift; echo "\$ python ks_det.py $*" > $C/$name.log; nice -n 10 python ks_det.py "$@" 2>&1 | grep -v Warn | grep -v "ratio = " >> $C/$name.log; rc=${pipestatus[1]}; echo "exit code $rc" >> $C/$name.log; echo "$name: exit $rc"; }
run a_d_e3   check $O/e3_xm2.json $O/e3_xm1.json $O/e3_xm3.json $O/e3_fine.json --acb=128 --range=-0.5,3
run c_e3     check $O/e3_xm2.json $O/e3_xm1.json $O/e3_xm3.json --mutate=dim
run a_d_p2D3 check $O/p2_D3_xm2.json $O/p2_D3_xm1.json $O/p2_D3_xm3.json $O/p2_D3_fine.json $O/p2_D3_X16.json --acb=128 --range=-0.5,100 --big=77.06+3j:12
run c_p2D3   check $O/p2_D3_xm2.json $O/p2_D3_xm1.json $O/p2_D3_xm3.json --mutate=dim
run a_d_p3D3 check $O/p3_D3_xm2.json $O/p3_D3_xm1.json $O/p3_D3_xm3.json $O/p3_D3_fine.json --acb=128 --range=-0.5,60 --big=46.5+3j:8
run c_p3D3   check $O/p3_D3_xm2.json $O/p3_D3_xm1.json $O/p3_D3_xm3.json --mutate=dim
for D in 4 6 8; do
  run a_d_e$D   check $O/e${D}_xm2.json $O/e${D}_xm1.json $O/e${D}_xm3.json --acb=128 --range=-0.5,12
  run c_e$D     check $O/e${D}_xm2.json $O/e${D}_xm1.json $O/e${D}_xm3.json --mutate=dim
  run a_d_p2D$D check $O/p2_D${D}_xm2.json $O/p2_D${D}_xm1.json $O/p2_D${D}_xm3.json --acb=128 --range=-0.5,40
  run c_p2D$D   check $O/p2_D${D}_xm2.json $O/p2_D${D}_xm1.json $O/p2_D${D}_xm3.json --mutate=dim
done
