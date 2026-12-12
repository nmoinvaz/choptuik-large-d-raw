#!/bin/bash
# resume_t.sh: resume lift1231t (D 3.125 M 512) from its checkpoints with a fresh 6 h cap (2 x 10800 s); same command, same tag
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3h
cd $O
bash tools/n_point.sh D3.125_M512_t_resume 512 $O/inputs/lift1231_D3.1250_M384.npz lift1231t 10800 --kc=100 --ks=600 --nodes=0.000313,0.000625,0.00125,0.0025,0.005,0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95 --renode_h=0.001
