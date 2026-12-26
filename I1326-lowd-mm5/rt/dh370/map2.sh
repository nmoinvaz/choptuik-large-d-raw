export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=2
PY=/home/nathan/Source/venv-1326k/bin/python; L=/home/nathan/Source/out-1326rt3/low; N=0.07,0.2,0.3,0.4,0.5,0.6,0.8
cd /home/nathan/Source/out-rt3start; : > map2.status
one() { D=$1; C=$2; T=${D}_c$C; nice -n 5 $PY /home/nathan/Source/choptuik-1326rt3/solver/rt/rt_shoot_map.py $L/A128_$D.npz k96_$T.rts --M=96 --cut=$C --nodes=$N > k96_$T.log 2>&1; r=$?
 for M in 48 64; do nice -n 5 $L/../rtshoot-default regrid k96_$T.rts k${M}_$T.rts --M=$M --nodes=$N > k${M}_$T.log 2>&1; nice -n 5 $L/../rtshoot-default resid k${M}_$T.rts >> k${M}_$T.log 2>&1; done; nice -n 5 $L/../rtshoot-default resid k96_$T.rts >> k96_$T.log 2>&1; echo "$T map $r" >> map2.status; }
for C in 13 17 21 25 0; do one 9.4 $C & done; wait; echo "map2 end" >> map2.status
