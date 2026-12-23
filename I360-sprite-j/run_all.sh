#!/usr/bin/env bash
# every command of the review, with its exit code; run from anywhere
W=$HOME/w360j/solver/proof/capd_flow
RAW=$HOME/raw360j
D=$RAW/I360-dh370/capd6a
B7=$RAW/I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json
B5=$RAW/I103-macm3/A_M2_6a_M5_sub1e-18.json
PY="nice -n 10 $HOME/venv/bin/python -I"
O=$HOME/out360j
L=$O/logs
run(){ name=$1; shift; echo "\$ $*" > $L/$name.log; "$@" >> $L/$name.log 2>&1; echo "exit $?" >> $L/$name.log; echo "$name: $(tail -1 $L/$name.log)"; }
cd $W
J2="$PY jump_second.py"
run rho7 $J2 rho $D/full/run.log $D/weights_M7.json --ref=0.148046206504445
run rho7_S5 $J2 rho $D/full/run.log $D/weights_M7.json --mutate=S5
run rho7_mine $J2 rho $D/full/run.log $O/stage2/weights_M7_mine.json --ref=0.148046206504445
run rho5 $J2 rho $D/m5run/run.log $O/m5/weights_M5.json --tag=x0.067 --ref=0.078947991741935
run rho5_S5 $J2 rho $D/m5run/run.log $O/m5/weights_M5.json --tag=x0.067 --mutate=S5
run rho5_mine $J2 rho $D/m5run/run.log $O/stage2/weights_M5_mine.json --tag=x0.067 --ref=0.078947991741935
for M in 7 5; do
  if [ $M = 7 ]; then H=$D/m7; B=$B7; else H=$D/m5; B=$B5; fi
  run start$M $J2 start $H/hull.json $H/c1.txt --b1=$B
  for m in rem0 noshift noconj; do run start${M}_$m $J2 start $H/hull.json $H/c1.txt --b1=$B --mutate=$m; done
done
run invtest $J2 invtest
run invtest_drop $J2 invtest --mutate=drop
run stored7 $J2 stored $B7 0.075 20 0.0625 1e-6 $O/stage2/stored_M7.json
run stored7pt $J2 stored $B7 0.075 20 0.0625 0 $O/stage2/stored_M7_pt.json
run stored5 $J2 stored $B5 0.08 20 0.067 1e-6 $O/stage2/stored_M5.json
run flat7 $J2 flat $D/weights_M7.json $B7 $O/stage2/stored_M7.json --out=$O/stage2/weights_M7_mine.json
run flat7_pt $J2 flat $D/weights_M7.json $B7 $O/stage2/stored_M7_pt.json --hbox=0
run flat7_sign $J2 flat $D/weights_M7.json $B7 $O/stage2/stored_M7_pt.json --hbox=0 --mutate=sign
run flat7_dropcep $J2 flat $D/weights_M7.json $B7 $O/stage2/stored_M7_pt.json --hbox=0 --mutate=dropcep
run flat5 $J2 flat $O/m5/weights_M5.json $B5 $O/stage2/stored_M5.json --out=$O/stage2/weights_M5_mine.json
# jump.py, run as written (its own checks and the values it prints)
JP="$PY jump.py"
run jp_rho7 $JP rho 7 $D/full/run.log x0.0625 $B7 $RAW/I360-win2/m7_cert015/lemma6a/lemma6a_M7_cert015.json $D/weights_M7.json --json=$O/logs/jp_rho7.json
run jp_rho5 $JP rho 5 $D/m5run/run.log x0.067 $B5 $HOME/w360j/solver/proof/lemmas_M_runs/lemma6a_M5_cert.json $O/m5/weights_M5.json
run jp_rho5_tol $JP rho 5 $D/m5run/run.log x0.067 $B5 $HOME/w360j/solver/proof/lemmas_M_runs/lemma6a_M5_cert.json $O/m5/weights_M5.json --tol=1e-3
run jp_invtest $JP invtest
run jp_invtest_dropE $JP invtest --mutate=dropE
mkdir -p $O/jp_start7 $O/jp_start5
run jp_start7 $JP start $B7 $O/jp_start7
run jp_inside7 $JP inside $O/jp_start7
run jp_inside7_shrink $JP inside $O/jp_start7 --mutate=shrink
run jp_start5 $JP start $B5 $O/jp_start5
run jp_inside5 $JP inside $O/jp_start5
run cross7 $J2 cross $D/full/run.log $RAW/I360-win2/m7_cert015/lemma6a/lemma6a_M7_cert015_B.json
run cross7_sign $J2 cross $D/full/run.log $RAW/I360-win2/m7_cert015/lemma6a/lemma6a_M7_cert015_B.json --mutate=sign
