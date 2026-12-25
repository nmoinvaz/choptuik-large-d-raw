#!/bin/bash
# resolve.sh OUT REPO PYTHON THREADS NICE JOB...   one job after another.
# JOB n:D:STATE       solution n at D from STATE by the recipe of wstd.sh (regrid to 0.15, own tail to 9 or, for 6, to 7 with D 47's above; kf 5,9,13; own to 13; kf 9,13)
# JOB grid:n:D:STATE  the 13-harmonic state again at M 48, hmob 0, tail tied to all its own quotients, 5 harmonics free: only the grid can move Delta
O=$1; R=$2; PY=$3; T=$4; N=$5; shift 5; cd "$R/hp" || exit 1; export OPENBLAS_NUM_THREADS=$T
A="--tail=5 --near=1e-10 --approach=held --dt=0.05 --dt_max=0.2 --steps=200 --ks=500 --threads=$T"
run() { nice -n $N "$PY" -u "$@"; }
one() {
  IFS=: read -r n D F <<< "$1"; S=$O/std_$n; X=$S/x15_$D; mkdir -p "$X"
  run form_s.py regrid $O/$F $X --x 0.15 --kc 260 --threads $T --allow_unraw || echo "the start fails the regrid bar: used as a start only"
  Z=$(ls $X/*_x0.15.npz 2>/dev/null | head -1); [ -n "$Z" ] || { run -c 'import json, sys, numpy as np; sys.exit(json.loads(np.load(sys.argv[1], allow_pickle=True)["meta"].item())["nodes"][0] != 0.15)' $O/$F && cp $O/$F $X/D${D}_x0.15.npz && Z=$X/D${D}_x0.15.npz; } || return 1
  if [ $n = 6 ]; then run $O/own_quot.py $Z 7 $O/std_6/q47.json $S/q1_$D.json; else run $O/own_quot.py $Z 9 $O/quot6.json $S/q1_$D.json; fi || return 1
  run ladder_reduce.py $Z $S/p1_D$D.npz --kf=5,9,13 --quot=$S/q1_$D.json --D=$D $A || return 1
  run $O/own_quot.py $S/p1_D$D.npz 13 $O/quot6.json $S/q2_$D.json || return 1
  run ladder_reduce.py $S/p1_D$D.npz $S/D$D.npz --kf=9,13 --quot=$S/q2_$D.json --D=$D $A
}
grid() {
  IFS=: read -r _ n D F <<< "$1"; S=$O/grid_$n; mkdir -p $S
  run $O/own_quot.py $O/$F 23 $O/quot6.json $S/q$D.json || return 1
  run -c 'import json, sys, numpy as np
z = dict(np.load(sys.argv[1], allow_pickle=True)); m = json.loads(z["meta"].item()); print("start", m["M"], m.get("hmob"), m["kc"], m["nodes"][:2]); m["hmob"] = 0.0; z["meta"] = np.array(json.dumps(m)); np.savez(sys.argv[2], **z)' $O/$F $S/start$D.npz || return 1
  run ladder_reduce.py $S/start$D.npz $S/D$D.npz --M=48 --kf=5 --quot=$S/q$D.json --D=$D $A
}
for j in "$@"; do echo "== $j $(date -u +%H:%M:%S)"; case $j in grid:*) grid "$j";; *) one "$j";; esac; echo "== $j rc $? $(date -u +%H:%M:%S)"; done
