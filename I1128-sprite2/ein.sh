#!/bin/sh
cd ~/w1128
exec nice -n 10 ~/venv/bin/python -u solver/lit_gaps_dss/slaving_bound.py ~/states/release_ls_h31_D250.0000.npz --fast=1 --einstein=1 > ~/out1128/einstein.log 2>&1
