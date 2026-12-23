set -e
. $HOME/Source/out-1326y/run/env.sh
S=$OUT/z1
T tune --M=7 --rho=0.10 --max_evals=30 --A=4.3595 --w=1.191 --p=4.3595,1.191,0.387217740860,0.018762499616,0.036211331678,0.003290529508,0.00338,0.00045 --out=$S/t7_r010.json --log=$S/t7_r010.log
T tune --M=7 --rho=0.12 --max_evals=30 --A=4.3595 --w=1.191 --from=$S/t7_r010.json --out=$S/t7_r012.json --log=$S/t7_r012.log
