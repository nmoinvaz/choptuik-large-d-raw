#!/bin/bash
cd ~/w361s/solver/proof
P="nice -n 10 $HOME/venv/bin/python lemmaz_group_second.py"
out=$HOME/out361s
run(){ name=$1; shift; echo "### $name: $*" ; "$@" > $out/$name.log 2>&1; echo "exit $?"; tail -n 14 $out/$name.log; }
run a_pairs $P --pairs=203,303,553 --procs=4
run b_multi $P --multi=303,553 --procs=4
run c_far $P --far=1437 --procs=4
run scan $P --scan=203,253,303,403,553,803,1437,3001 --procs=4
run gate $P --gate=6001 $HOME/tab361r/crude351.pkl $HOME/tab361r/t99_2910.pkl
run lemmaE $P --lemmaE
run F $P --F
run consts $P --consts
run l2 $P --l2
echo "### mutations (each should exit 1 unless predicted otherwise)"
run m_gate1e9_group $P --pairs=203,303 --procs=4 --mutate=gate1e9
run m_gate1e9_F $P --F --mutate=gate1e9
run m_gate1e120_group $P --pairs=203,303 --procs=4 --mutate=gate1e120
run m_twice $P --pairs=203,303 --procs=4 --mutate=twice
run m_nogamma $P --pairs=203,303 --procs=4 --mutate=nogamma
run m_lemE_rest $P --lemmaE --mutate=lemE_rest
run m_lemE_T $P --lemmaE --mutate=lemE_T
run m_l2_dec $P --l2 --mutate=l2_dec
