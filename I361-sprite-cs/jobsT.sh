cd ~/w361cs
D=solver/inner_conv/data
S=~/out361cs/states
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second_backward.py $S/inf_M21_J46.npy 21 46 --scan --lam=0.2646 --out=$D/series_second_backward_M21_J46.csv > ~/out361cs/jobsT1.log 2>&1
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second_backward.py $S/inf_M7_J46.npy 7 130 --scan --lam=0.2646 --rhos=0.02,0.035,0.05,0.065 --ss=0 --jbs=8,16,24,32,40,60,80,100 --mbs=7 --out=$D/series_second_backward_M7_J130.csv > ~/out361cs/jobsT2.log 2>&1
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second_pair.py $S/inf_M7_J46.npy 7 130 0.2646 --scan --rhos=0.02,0.035,0.05 --ss=0 --jbs=8,16,24,32,40,60,80,100,120 --mb=7 --out=$D/series_second_pair_M7_J130.csv > ~/out361cs/jobsT3.log 2>&1
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second_pair.py $S/inf_M21_J46.npy 21 46 0.2646 --scan --rhos=0.02,0.035 --ss=0,0.35 --jbs=8,16,24,32,40 --mb=21 --out=$D/series_second_pair_M21_J46.csv > ~/out361cs/jobsT4.log 2>&1
nice -n 10 ~/venv/bin/python solver/inner_conv/series_second_tails_d.py $S/inf_M15_J46.npy 15 46 0.2646 0.035 0 1000,250,100,70,50,40,34 --out=$D/series_second_tails_d_M15.csv > ~/out361cs/jobsT5.log 2>&1
echo done > ~/out361cs/jobsT.done
