#!/bin/sh
# queue_n8.sh : after the 64-point walk, D 30 with the last node at 0.85 (the control) and D 35, 40, 46 at 0.8, all on 48 points
cd /Users/nathan/Source/out-1328s4 || exit 1
wait-arriba log --existing --pattern 'walk to 24 exit' top63.out --timeout 3h || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 RAYON_NUM_THREADS=5
P=/Users/nathan/Source/venv-1328s4/bin/python
start() {  # D IN QUOT XLAST DIR [lastnode's flags]
  D=$1 IN=$2 QUOT=$3 XL=$4 DIR=$5; shift 5
  mkdir -p $DIR && cp $QUOT $DIR/D$D.quot.json && nice -n 12 $P -u noise/lastnode.py $IN $DIR/D$D.quot.json 48 $XL $DIR/D$D.npz "$@"
}
start 30 run48x/D30.npz xl48/D30.quot.json 0.85 xl85 && ./m48y.sh 30 xl85 500 run48x85 13 33
start 35 top33/D35.npz top33/D35.quot.json 0.8 xn35 && ./m48y.sh 35 xn35 500 top33n8 13 33
start 40 lift48/D40.npz lift48/D40.quot.json 0.8 xn40 --top=23 && ./m48y.sh 40 xn40 500 top23n8 13 23
start 46 raw/I1326-fourth-macm3/s/d46/m48_h23.npz lift48/D40.quot.json 0.8 xn46 --top=23 --kf=23 && ./m48y.sh 46 xn46 500 top23n8 23 23
echo "queue_n8 done $(date -u +%H:%M)"
