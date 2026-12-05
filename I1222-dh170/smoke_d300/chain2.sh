#!/bin/bash
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/smoke
IN=/home/nathan/Source/choptuik-large-d-raw-push/I1098-mm5/kfree300/release_ls_h23_D300.0000.npz
date -u '+%H:%M:%S UTC stepped pair start' > $S/chain2_order.txt
$S/smoke2.sh /home/nathan/Source/choptuik-1222/hp $S/st2_new $IN 25,27 --joint 1 --kmax 31 --jac_by 25:qq,27:qq --outer 1
date -u '+%H:%M:%S UTC joint done' >> $S/chain2_order.txt
$S/smoke2.sh /home/nathan/Source/choptuik-nk/hp $S/st2_old $IN 25,27 --kmax 31 --jac_by 25:qq,27:qq --outer 1
date -u '+%H:%M:%S UTC chain2 done' >> $S/chain2_order.txt
