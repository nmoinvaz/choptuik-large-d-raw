cd ~/w361cs
J=$1
DL="100,80,60,50,45,40,36,33,30,28,26,24,22,21,20,19,18,17,16,15,14"
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py finite --M 9 --J0 $J --D "$DL" --lam 0.2646 --chord 1 --state ~/out361cs/states/inf_M9_J46.npy --out ~/out361cs/finite_scaledM9_J$J.csv
