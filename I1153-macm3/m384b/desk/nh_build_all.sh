#!/bin/bash
cd ~/Source/choptuik-large-d-raw-i1153/I1153-macm3/m384b
source ~/Source/venv-macm3-i1153b/bin/activate
b() { nice -n 10 caffeinate -is python -I desk/node_half_build.py "$@" 2>&1 | tail -2; }
b seedjumps/seed384_D3.0155.npz nh/nh_seed384_D3.0155.npz
b seeds/seed384_from320_D3.0160.npz nh/nh_seed384_D3.0160.npz
b lift3028/seed384_D3.0280.npz nh/nh_seed384_D3.0280.npz
b seedjumps/seed384_D3.0155.npz nh/mut_seed384_D3.0155.npz 1.01
b seedjumps/seed384_D3.0155.npz nh/nh10_seed384_D3.0155.npz 1 10
