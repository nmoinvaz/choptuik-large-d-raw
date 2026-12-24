cd ~/w361cs
D=solver/inner_conv/data
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py theirs --state ~/out361cs/states --out $D/series_second_theirs.csv > ~/out361cs/jobsU1.log 2>&1
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second.py c0test --M 9,11,13,15,17,21 --J0 46 --D 100 --state ~/out361cs/states --out $D/series_second_c0test.csv > ~/out361cs/jobsU2.log 2>&1
echo done > ~/out361cs/jobsU.done
