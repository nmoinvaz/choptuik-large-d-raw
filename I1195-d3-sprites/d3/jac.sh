cd ~/w1195d3/solver/rt/shoot; export RAYON_NUM_THREADS=2
S=~/out1195d3/w/W3.003.rts
{ for a in "" "--fd_mutate=eps" "--fd_mutate=wsrc"; do
  nice -n 10 target/quick/examples/jac_check $S --cols=20 $a 2>&1 | tail -1; echo "jac_check $a exit ${PIPESTATUS[0]}"; done
  nice -n 10 target/quick/examples/jac_check ~/in1195/D3.003.rts --cols=20 2>&1 | tail -1; echo "jac_check (w and D state) exit ${PIPESTATUS[0]}"; } > ~/out1195d3/jac_check.txt
