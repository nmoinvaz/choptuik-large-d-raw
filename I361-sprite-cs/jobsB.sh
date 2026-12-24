cd ~/w361cs
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py basin --M 3 --J0 16 --Jmax 40 --ntrial 38 --pert 0.1 --out ~/out361cs/basin_M3.csv
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py basin --M 5 --J0 20 --Jmax 44 --ntrial 38 --pert 0.1 --out ~/out361cs/basin_M5.csv
