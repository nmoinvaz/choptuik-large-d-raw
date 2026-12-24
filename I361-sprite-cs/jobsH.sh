cd ~/w361cs
DL="100,70,50,40,34,31,28,25,22,20,18,16"
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py finite --M 15 --J0 110 --D "$DL" --state ~/out361cs/states/inf_M15_J46.npy --out ~/out361cs/finite_deepH.csv
