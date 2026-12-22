#!/bin/sh
cd ~/w1128
exec nice -n 10 ~/venv/bin/python -u solver/lit_gaps_dss/slaving_bound.py --rows=1 > ~/out1128/run3.log 2>&1
