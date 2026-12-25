cd ~/w1195d3
B=solver/rt/shoot/target/quick/rtshoot; O=~/out1195d3/eps0; D=~/out1195d3/walk_eps3
export RAYON_NUM_THREADS=6
f() { echo $D/eps$1.rts; }
A=($(f 0.0026242557505176465) $(f 0.0026322557505176467) $(f 0.0026422557505176468) $(f 0.0026502557505176465) $(f 0.002662255750517647) $(f 0.002672255750517647))
Bw=($(f 0.0026242557505176465) $(f 0.0028022557505176468) $(f 0.003022255750517647) $(f 0.0032722557505176467) $(f 0.0036222557505176467) $(f 0.004422255750517647))
~/venv/bin/python solver/rt/rt_d3_start.py $O/A_o2.rts --order=2 "${A[@]}" > $O/A_o2.txt
~/venv/bin/python solver/rt/rt_d3_start.py $O/B_o2.rts --order=2 "${Bw[@]}" > $O/B_o2.txt
~/venv/bin/python solver/rt/rt_d3_start.py $O/B_o1.rts --order=1 "${Bw[@]}" > $O/B_o1.txt
# the plain D = 3 start: W = 0 with B_o2's other unknowns
~/venv/bin/python - <<'PY'
import sys, os
sys.path.insert(0, 'solver/rt'); import rt_shoot as rs
O = os.path.expanduser('~/out1195d3/eps0')
h, z = rs.read(O + '/B_o2.rts', W=True); z = z[0]; M = h['M']
for k in range(len(h['nodes'])): z[3*M+7*M*k:3*M+7*M*k+M] = 0.0
rs.write(O + '/B_o2_W0.rts', 0.0, M, h['nodes'], [z], True)
PY
for s in A_o2 B_o2 B_o1 B_o2_W0; do
  $B regrid $O/$s.rts $O/${s}_M96.rts --M=96 --kc=240 --ks=160
  echo "== $s M96"; ( time nice -n 10 $B newton $O/${s}_M96.rts $O/${s}_M96_out.rts --kc=240 --ks=160 --constraint=1e-6 --ends=dd ) > $O/${s}_M96.log 2>&1
  tail -4 $O/${s}_M96.log | cut -c1-250
done
echo done
