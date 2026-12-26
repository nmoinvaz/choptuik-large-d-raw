export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=2
PY=/home/nathan/Source/venv-1326k/bin/python; L=/home/nathan/Source/out-1326rt3/low; N=0.07,0.2,0.3,0.4,0.5,0.6,0.8
cd /home/nathan/Source/out-rt3start; : > map.status
one() { D=$1; nice -n 5 $PY /home/nathan/Source/choptuik-1326rt3/solver/rt/rt_shoot_map.py $L/A128_$D.npz p96_$D.rts --M=96 --cut=13 --nodes=$N > p96_$D.log 2>&1; r=$?
 nice -n 5 $L/../rtshoot-default regrid p96_$D.rts p32_$D.rts --M=32 --nodes=$N > p32_$D.log 2>&1; r2=$?; nice -n 5 $L/../rtshoot-default resid p32_$D.rts >> p32_$D.log 2>&1; echo "$D map $r regrid $r2" >> map.status; }
for D in 12.5263 12 11.4 10.7 9.4; do one $D & done; wait; echo "map end" >> map.status
