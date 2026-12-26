# chain64b.sh: the chain again from D 8.5 with each start's period set along the weak direction, two solved states apart in the period
cd ~/Source/out-rt3low/s4c64; P=~/Source/venv-1326t/bin/python; N=0.05,0.15,0.25,0.35,0.45,0.55,0.65,0.75,0.84,0.93; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
R="--kc=200 --ks=400 --weak=170 --tau_c=1e-8 --pass=1e-4 --tol=1e-6 --noise=1e-12,1e-16 --iter=8"
for f in s_8.5 b_8.5; do ../rtl9 regrid w/$f.rts w/${f}_64.rts --M=64 --nodes=$N --kc=200 --ks=400 > w/$f.log 2>&1; done
cp b_8.5.rts w/high_8.5.rts; $P tilt.py b_8.5.rts 5.447632835 w/b_8.5_64.rts w/s_8.5_64.rts st/8.5.rts
A=w/b_8.5_64.rts; B=w/s_8.5_64.rts
while read D T; do
  near=$(ls st | grep "^[0-9.]*rts$" | sort -n | head -6 | sed "s#^#st/#")
  ../rtl9 predict q_$D.rts $(echo $near) --to=$D --by=1/D > q_$D.log 2>&1; echo "D $D from" $near
  $P tilt.py q_$D.rts $T $A $B start_$D.rts || break
  ../rtl9 newton start_$D.rts c_$D.rts $R > c_$D.log 2>&1; echo "END rc $?" >> c_$D.log; grep -v lowest c_$D.log | cut -c1-230
  grep -q "^SOLVED" c_$D.log || break
  $P tilt.py c_$D.rts $T $A $B st/$D.rts
done <<L
8 5.843296289
7.5 6.32130
7 6.9085
L
echo "END"
