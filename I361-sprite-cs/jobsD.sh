cd ~/w361cs
for M in 5 7 9 11 13 15 17 21; do
 for J in 16 24 32 46; do
  nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py finite --M $M --J0 $J --D 1000,250,100 --state ~/out361cs/states/inf_M${M}_J46.npy --out ~/out361cs/finite_hi.csv
 done
done
