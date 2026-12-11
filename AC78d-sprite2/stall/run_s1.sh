#!/bin/bash
# S1: one setting per line "name options"; s_reach from the last record of leg3f.jsonl
source VENV/bin/activate
export FCS_RAW=RAW ECSWITCHY=1.1234
cd SPRITE_OUT/stall
name=$1; shift
nice -n 10 python3 CHECKOUT/solver/matter/fluid_css_b_stall.py reachmax RAW/AC78c-sprite2/hB_cont/leg3f.jsonl "$@" > s1_$name.log 2>&1
echo "$name exit $?" >> s1_exit.txt
