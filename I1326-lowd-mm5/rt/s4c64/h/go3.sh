# go3.sh: test 3 of --hold: solution 4 at D 8.5 from the walk at 5.4476268, 64 points; --curve lets a stage end at 1e-4
cd ~/Source/out-rt3low/s4c64/h; T=~/Source/out-rt3low/h7.sh
bash $T $PWD ../../rth2 w8.5_64.rts m8.5_64 200 400 170 1e-5 --curve=1e-14 --tol=1e-6
