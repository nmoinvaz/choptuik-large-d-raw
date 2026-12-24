cd ~/w361cs
# excited zeros at M = 3 (solver/proof/data/excited_echo_zeros_M3.csv): second, third, fourth
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py chain --M 3 --J0 41 --Jmax 80 --tol 1e-12 --start 3.77059458050512828441054,1.12859250448639893999616,0.28036654632493338873929,0.01035351667408314161843 --out ~/out361cs/exc2.csv
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py chain --M 3 --J0 41 --Jmax 80 --tol 1e-12 --start 4.32419977130428856355996,1.12625554946843702345726,0.39059231255388427373208,0.00925936150529726369932 --out ~/out361cs/exc3.csv
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py chain --M 3 --J0 41 --Jmax 80 --tol 1e-12 --start 5.00361635360983814638323,1.40365149206048699560106,0.40253518874339583225519,0.00767167507625360237554 --out ~/out361cs/exc4.csv
