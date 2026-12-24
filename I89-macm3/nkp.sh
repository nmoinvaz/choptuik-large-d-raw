#!/bin/bash
# the first program's runs as their logs state them, with --save for the centre
O=/Users/nathan/Source/out-89
run() { D=$1; shift; $O/drive.sh nkp_$D nk_point.py $O/in/v_$D.json $D "$@" --rho=41/1024 --save=$O/nkp/c_$D.json; }
for D in "$@"; do case $D in
  100000) run 100000 50 27 --Jc=90 --Mc=51 --M2=85;;
  10000) run 10000 50 27 --Jc=90 --Mc=51 --M2=85;;
  1000) run 1000 60 31 --Jc=130 --Mc=71 --M2=101;;
  300) run 300 66 31 --Jc=110 --Mc=61 --M2=121;;
esac; done
