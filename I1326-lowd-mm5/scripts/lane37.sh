# lane37.sh: solution 3: D 3.067 from a moved start on 128 points; the points whose constraint is above 1e-6 on more points; other nodes at D 3.05
cd ~/Source/out-rt3low; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1; PY=~/Source/venv-1326t/bin/python
~/.local/bin/wait-arriba log --pattern '^END' --existing --interval 5s --timeout 3600s fine64b.log > /dev/null 2>&1
mkdir -p kick; W=rtwalk/s3
./rtl6L resid $W/nodes192/start_3.067.rts --kc=288 --ks=280 > kick/resid_3.067_new_nodes.log 2>&1
./rtl6L resid $W/fine192/3.067.rts --kc=384 > kick/resid_3.067_own_nodes.log 2>&1
for e in 1e-5 1e-3; do
  ./rtl6L newton $W/M128/3.067.rts kick/3.067_$e.rts --kick=$e --kc=256 --ks=240 --weak=288 --fast=1 --iter=8 --noise=1e-12,1e-19,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 > kick/3.067_$e.log 2>&1
  echo "END rc $?" >> kick/3.067_$e.log
done
$PY rt_low13.py fine $W 3 3.35 3.4 3.55 --exe=./rtl6L --threads=4 > fine128.log 2>&1; echo "END rc $?" >> fine128.log
$PY rt_low13.py fine $W 3 4.05 4.1 4.16 4.22 4.28 --exe=./rtl6L --threads=4 > fine96.log 2>&1; echo "END rc $?" >> fine96.log
$PY rt_low13.py nodes $W 3 3.05 --kc=288 --exe=./rtl6L --threads=4 > nodes5.log 2>&1; echo "END rc $?" >> nodes5.log
