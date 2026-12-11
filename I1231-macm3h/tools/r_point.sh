#!/bin/bash
# r_point.sh: item 4 resume, one call from its ckpt (same command and tag as the first run, --it_max=1); limit 8 h = 2 x 14400
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3h
bash tools/n_point.sh D3.06875_M512_pass2_resume 512 $O/inputs/lift1231h_D3.068750_M512.npz lift1231p 14400 --it_max=1
