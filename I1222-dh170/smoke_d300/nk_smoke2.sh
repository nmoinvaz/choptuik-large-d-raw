#!/bin/bash
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/smoke
IN=/home/nathan/Source/choptuik-large-d-raw-push/I1098-mm5/kfree300/release_ls_h23_D300.0000.npz
COMMON="--kmax 31 --jac_by 25:qq,27:qq --inner nk --target nk --nk_pc= --ddelta 1e-23 --tol_h 1e-7 --outer 1 --inner_chord 0"
date -u '+%H:%M:%S UTC old start' > $S/nk2_order.txt
$S/smoke2.sh /home/nathan/Source/choptuik-nk/hp $S/nk2_old $IN 25,27 $COMMON
date -u '+%H:%M:%S UTC new start' >> $S/nk2_order.txt
$S/smoke2.sh /home/nathan/Source/choptuik-1222/hp $S/nk2_new $IN 25,27 --joint 1 $COMMON
date -u '+%H:%M:%S UTC both done' >> $S/nk2_order.txt
