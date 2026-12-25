cd ~/rtc; export RAYON_NUM_THREADS=7
run() { # name, args
  n=$1; shift
  for v in old new; do ./$v/shoot/target/quick/rtshoot "$@" > cmp/${n}_$v.txt 2>&1; echo "rc $?" >> cmp/${n}_$v.txt; done
  echo "$n done $(date -u +%T)"
}
mkdir -p cmp
A=d4_M16.rts
run rate modes $A --rates=0.72
run scan modes $A --scan=0.1,0.9,3
run dense modes $A --scan=0.1,0.9,3 --lu=dense
run cone modes $A --rates=0.72 --mutate=cone
run coef modes $A --rates=0.72 --mutate=coef
run poly modes $A --rates=0.72 --poly=8 --span=0.6,0.85
run vec modes $A --vectors=r_d4_M16.bin --refine=1 --out=cmp/v.bin
run box modes $A --box=0.085,0.125,0.48,0.52
for v in old new; do ./$v/shoot/target/quick/rtshoot modes $A --beyn=0.73,0,0.05,0.05,8,4 --out=cmp/b_$v.bin > cmp/beyn_$v.txt 2>&1; echo "rc $?" >> cmp/beyn_$v.txt; ./$v/shoot/target/quick/rtshoot jac $A cmp/j_$v.bin > cmp/jac_$v.txt 2>&1;  echo "rc $?" >> cmp/jac_$v.txt; done
cmp cmp/b_old.bin cmp/b_new.bin && echo "beyn same bytes"; cmp cmp/j_old.bin cmp/j_new.bin && echo "jac same bytes"
echo finished
