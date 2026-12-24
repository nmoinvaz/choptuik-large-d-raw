cd ~/w361cs
J=$1
DL="100,90,80,70,60,50,45,40,37,34,32,30,28,26,24,22,21,20,19,18,17,16,15"
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py finite --M 15 --J0 $J --D "$DL" --lam 0.2646 --chord 1 --state ~/out361cs/states/inf_M15_J46.npy --out ~/out361cs/finite_scaled_J$J.csv
