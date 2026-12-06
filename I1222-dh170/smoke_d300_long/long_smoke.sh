#!/bin/bash
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/bbf090d7-af56-436d-8e4b-04ac64149ad0/scratchpad/smoke
IN=/home/nathan/Source/choptuik-large-d-raw-push/I1098-mm5/kfree300/release_ls_h23_D300.0000.npz
COMMON="--kmax 31 --jac_by 25:qq,27:qq --inner nk --target nk --nk_pc= --ddelta 1e-23 --tol_h 1e-7 --outer 1 --inner_chord 0 --joint 1"
HP=/home/nathan/Source/choptuik-1222/hp
rm -rf $S/lg_default $S/lg_long $S/lg_ctl
date -u '+%F %T UTC default start' > $S/lg_order.txt
$S/smoke2.sh $HP $S/lg_default $IN 25,27 $COMMON
date -u '+%F %T UTC long start' >> $S/lg_order.txt
$S/smoke2.sh $HP $S/lg_long $IN 25,27 $COMMON --nk_long 1 --nk_max 12 --nk_cap_s 100000 --nk_stall 0
date -u '+%F %T UTC ctl start' >> $S/lg_order.txt
$S/smoke2.sh $HP $S/lg_ctl $IN 25,27 $COMMON --nk_long 1 --nk_max 12 --nk_step_tol 1e-12
date -u '+%F %T UTC done' >> $S/lg_order.txt
