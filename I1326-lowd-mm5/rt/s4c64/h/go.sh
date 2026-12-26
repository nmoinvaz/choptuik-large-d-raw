# go.sh: test 3 of --hold: solution 4 at D 8.5 from the walk at 5.4476268, 64 and then 96 points
cd ~/Source/out-rt3low/s4c64/h; T=~/Source/out-rt3low/h7.sh
bash $T $PWD ../../rth w8.5_64.rts h8.5_64 200 400 170 1e-5
bash $T $PWD ../../rth v8.5_96.rts h8.5_96 240 480 250 1e-5
