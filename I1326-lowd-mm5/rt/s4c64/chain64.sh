# chain64.sh: solution 4 on 64 points and ten nodes nearer to the ends: the states at D 9 to 14, then starts at D 8.5, 8, 7.5 and 7, their periods kept from the start
cd ~/Source/out-rt3low; mkdir -p s4c64/st; cd s4c64; P=~/Source/venv-1326t/bin/python; N=0.05,0.15,0.25,0.35,0.45,0.55,0.65,0.75,0.84,0.93; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
for D in 9 10 11 12 13 14; do ../rtl9 regrid in/$D.rts st/$D.rts --M=64 --nodes=$N --kc=200 --ks=400 > st/$D.log 2>&1 || echo "regrid $D rc $?"; done
$P desc64.py 8.5 5.447632835 && grep -q "^SOLVED" b_8.5.log && cp b_8.5.rts st/8.5.rts && $P desc64.py 8 5.843296289 && grep -q "^SOLVED" b_8.log && cp b_8.rts st/8.rts && $P desc64.py 7.5 6.32130 && grep -q "^SOLVED" b_7.5.log && cp b_7.5.rts st/7.5.rts && $P desc64.py 7 6.9085 && grep -q "^SOLVED" b_7.log && cp b_7.rts st/7.rts
echo "END rc $?"
