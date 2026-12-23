set -e
. /Users/nathan/Source/out-1326y/run/env.sh
S=/Users/nathan/Source/out-1326y/z2/m7
T tune --M=7 --rho=0.12 --max_evals=30 --A=4.93490 --w=1.26710 --from=$S/g1.json --out=$S/u012.json --log=$S/u012.log
T locate --M=7 --rho=0.12 --start=4.93490,1.26710 --from=$S/u012.json --dir=$S/loc012b --J=-3.894830e-22,-1.277309e-21,6.606337e-22,-3.164086e-23 --cap=0.002 --tol=2e-8 --iters=10
