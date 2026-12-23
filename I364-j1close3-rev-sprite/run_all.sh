#!/bin/bash
# every command of the review with its exit code: logs in ~/out364y/final, one line per command in exits.txt
cd ~/w364y/solver/proof
PY=~/venv/bin/python
OUT=~/out364y/final
D73=~/raw364y/I364-j1close3-sprite/scan/L73
: > $OUT/exits.txt
run() { name=$1; shift; (ulimit -v 4500000; nice -n 10 "$@" > $OUT/$name.log 2>&1); echo "$name $? :: $*" | sed "s|$HOME|~|g" >> $OUT/exits.txt; }
SEG=j1_close_M3_seg_0.0045.json,j1_close_M3_seg_0.0072.json,j1_close_M3_seg_0.00855.json
FLW=j1_close_M3_flow_0.0045.json,j1_close_M3_flow_0.0072.json,j1_close_M3_flow_0.00855.json
C82="--seg=$SEG --flows=$FLW --eps=j1_close_M3_eps.json --inputs=j1_close_M3_inputs.json --h2=j1_close_M3_h2.json --jarc=b8m3_lcj_arc_M3_L82.json --result=j1_close_M3_result.json"
C73="--seg=$D73/seg_0.0045.json,$D73/seg_0.0072.json,$D73/seg_0.00855.json --flows=$FLW --eps=j1_close_M3_eps.json --inputs=$D73/inputs.json --h2=$D73/bridge.json --jarc=b8m3_lcj_arc_M3_L20.json --result=$D73/close_pad1e-10.json --pad=1e-10"
run counts $PY j1_close_M3_rev.py counts
run counts_m1 $PY j1_close_M3_rev.py counts --mutate=m1
run schwarz $PY j1_close_M3_rev.py schwarz
run schwarz_no2 $PY j1_close_M3_rev.py schwarz --mutate=no2
run holo $PY j1_close_M3_rev.py holo
run holo_noi $PY j1_close_M3_rev.py holo --mutate=noi
run close82 $PY j1_close_M3_rev.py close $C82
run close82_count1 $PY j1_close_M3_rev.py close $C82 --mutate=count1
run close82_slow $PY j1_close_M3_rev.py close $C82 --mutate=slow
run close82_slow6 $PY j1_close_M3_rev.py close $C82 --mutate=slow6
run close73 $PY j1_close_M3_rev.py close $C73
run close73_count1 $PY j1_close_M3_rev.py close $C73 --mutate=count1
run chain82 $PY j1_close_M3_rev.py chain --bridge=j1_close_M3_h2.json --lnn=82 --pad=1e-12 --region=j1_close_M3_region_82.json --peak=j1_close_M3_peak.json
run chain82_self $PY j1_close_M3_rev.py chain --bridge=j1_close_M3_h2.json --lnn=82 --pad=1e-12 --region=j1_close_M3_region_82.json --peak=j1_close_M3_peak.json --mutate=self
run chain82_improve1 $PY j1_close_M3_rev.py chain --bridge=j1_close_M3_h2.json --lnn=82 --pad=1e-12 --region=j1_close_M3_region_82.json --peak=j1_close_M3_peak.json --mutate=improve1
run chain73 $PY j1_close_M3_rev.py chain --bridge=$D73/bridge.json --lnn=73 --pad=1e-10 --region=j1_close_M3_region_73.json --peak=$D73/peak.json
run chain73_self $PY j1_close_M3_rev.py chain --bridge=$D73/bridge.json --lnn=73 --pad=1e-10 --region=j1_close_M3_region_73.json --peak=$D73/peak.json --mutate=self
run domain73 $PY j1_close_M3_rev.py domain --region=j1_close_M3_region_73.json
run domain73_rp $PY j1_close_M3_rev.py domain --region=j1_close_M3_region_73.json --mutate=rp
run margins82 $PY j1_close_M3_rev.py margins $C82 --lnn=82 --pad=1e-12
run margins73 $PY j1_close_M3_rev.py margins $C73 --lnn=73
run seg_r1.002 $PY j1_close_M3_rev.py seg --ratio=1.002 --compare=j1_close_M3_seg_0.00855.json --out=$OUT/seg_r1.002.json
run seg_r1.0003 $PY j1_close_M3_rev.py seg --ratio=1.0003 --compare=j1_close_M3_seg_0.00855.json --out=$OUT/seg_r1.0003.json
run extrap $PY j1_close_M3_rev.py extrap --a=$OUT/seg_r1.002.json --b=$OUT/seg_r1.0003.json --compare=j1_close_M3_seg_0.00855.json
run pts $PY j1_close_M3_rev.py pts --out=$OUT/pts.json
run G $PY j1_close_M3_rev.py G --z=1e-4,0.00855 --samples=600 --iters=8 --compare=j1_close_M3_seg_0.00855.json
run G_stored4 $PY j1_close_M3_rev.py G --z=0.00855 --samples=100 --iters=3 --compare=j1_close_M3_seg_0.00855.json --mutate=stored4
run Gball $PY j1_close_M3_rev.py Gball --cells=0.00773:0.00855,0.001:0.0011 --ratio=1.02
# the ten worst G cells (about 5 min a cell; run in 4 processes): K = 96, P split 2 x 2
for c in 0.00773:0.00855 0.00699:0.00773 0.00632:0.00699 0.00571:0.00632 0.00516:0.00571 0.00467:0.00516 0.00422:0.00467 0.00381:0.00422 0.00345:0.00381 0.00312:0.00345; do
  [ -n "$GBALL10" ] && run Gball_$c $PY j1_close_M3_rev.py Gball --cells=$c --ratio=1.02 --K=96 --splitP=2
done
run Gz $PY j1_close_M3_rev.py Gz --pts=0.00535:1.8708,0.0045:1.8708,0.0035:1.8708,0.0052:1.5,0.0057:1.0,0.006:0.4,0.006:0.0
run wpad73 $PY j1_close_M3_rev.py wpad --L0=73 --Z=0.0027
run wpad82 $PY j1_close_M3_rev.py wpad --L0=82 --Z=0.0020935 --xmax=5.5e4
mkdir -p ~/out364y/brk2
run break $PY j1_close_M3_rev.py break --dir=$HOME/out364y/brk2 --seg=$SEG --flows=$FLW --eps=j1_close_M3_eps.json --inputs=j1_close_M3_inputs.json --h2=j1_close_M3_h2.json --peak=j1_close_M3_peak.json --jarc=b8m3_lcj_arc_M3_L82.json
