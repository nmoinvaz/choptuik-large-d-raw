#!/bin/bash
# every planted check of the final rt_ladder.py and rt_rowcount.py: logs/final/NAME.log and codes.txt
cd "$(dirname "$0")" && mkdir -p logs/final
P="nice -n 10 /Users/nathan/venv-314/bin/python -u"; R=/Users/nathan/Source/choptuik-sa-i1023/solver/rt
go() { n=$1 want=$2; shift 2; $P "$@" > logs/final/$n.log 2>&1; rc=$?; echo "$n: exit $rc, must be $want: $([ $rc = $want ] && echo OK || echo BAD)" >> logs/final/codes.txt; }
: > logs/final/codes.txt
go same 0 $R/rt_ladder.py same in/I1023-mac/grids/states/U0_101.npz
for c in branch family grid rows; do go planted_$c 0 $R/rt_ladder.py planted $c; done
go planted_branch_lambda2 1 $R/rt_ladder.py planted branch --mutate=lambda2
go planted_branch_noise 1 $R/rt_ladder.py planted branch --mutate=noise
go planted_grid_samegrid 1 $R/rt_ladder.py planted grid --mutate=samegrid
go planted_rows_norows 1 $R/rt_ladder.py planted rows --mutate=norows
go exponent_plant 0 $R/rt_ladder.py exponent cloud/dirs/141 --plant
go exponent_plus 1 $R/rt_ladder.py exponent cloud/dirs/141 --plant --mutate=plus
go exponent_141 0 $R/rt_ladder.py exponent cloud/dirs/141
go weighted_141 0 $R/rt_ladder.py weighted cloud/dirs/141
go weighted_kappa1 1 $R/rt_ladder.py weighted cloud/dirs/141 --mutate=kappa1
go rows_101 0 $R/rt_ladder.py rows cloud/dirs/101x86 cloud/dirs/101k7
go rowcount_8x11 0 $R/rt_rowcount.py --grids 8x11 --horizon 0,3
go rowcount_norow 1 $R/rt_rowcount.py --grids 8x11 --mutate=norow
go rowcount_nophase 1 $R/rt_rowcount.py --grids 8x11 --mutate=nophase
echo END >> logs/final/codes.txt
