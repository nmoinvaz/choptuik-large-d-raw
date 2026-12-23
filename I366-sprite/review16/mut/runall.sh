#!/bin/zsh
cd ~/w366r/solver/proof
A=(--L0=84 --dU=16 --dth=0.15 --pp=640 --L=80 --rY=0.2 --ustar=0.00850084 --b5=b5_bounds_k0.3_Z0.0089.json --h8log=b8m_h8_K4_L73.89_d0_1e7_zb0.0089.json --flowcsv=data/n0_flow_u0.0085.csv --nocompare)
o=~/out366r/mut/final; mkdir -p $o; rm -f $o/exits.txt
r() { n=$1; shift; nice -n 10 ~/venv/bin/python ~/out366r/mut/run.py "$@" > $o/$n.log 2>&1; echo "$n exit $?" >> $o/exits.txt; }
r base none $A --rcf=1.5 &
r jacCC jacCC $A --rcf=1.5 &
r dropP dropP $A --rcf=1.5 &
r rcf0.9 none $A --rcf=0.9 &
wait
r junction junction $A --rcf=1.5
