#!/bin/bash
# run_old.sh : t5's m393 item 1 (2026-12-16 03:2x UTC). old_1 = base_1's command (same directory, same bench_step.py, same state,
# --threads P) on venv-1274's interpreter, out $R/old_1. It runs main's scripts on the old kernel on purpose. A failure is reported,
# not fixed. Test overrides: BENCH_R, BENCH_PYOLD, BENCH_Z, DRY=1.
S=$HOME/Source; RAW=$S/raw-1274
R=${BENCH_R:-$RAW/I1295-mm5/bench}
Z=${BENCH_Z:-$RAW/I1153-mm5/frontier/h22/W37/nh30975h22w_D3.009750_M320.npz}
X=$S/choptuik-i1295/hp/i1295/bench_step.py
WB=$S/choptuik-i1294
PYO=${BENCH_PYOLD:-$S/venv-1274/bin/python}
P=$(sysctl -n hw.perflevel0.physicalcpu)
stamp() { date -u '+%F %T'; }
name=old_1
echo "$(stamp) $name: cd $WB/hp && $PYO $X step $R/$name $Z --threads $P"
if [ -n "$DRY" ]; then exit 0; fi
echo "start $(stamp)" > "$R/$name.log"
( cd "$WB/hp" && env -u HP_FFT_DMAT /usr/bin/time -l -o "$R/$name.time" nice -n 10 timeout 5400 "$PYO" "$X" step "$R/$name" "$Z" --threads "$P" ) >> "$R/$name.log" 2>&1
rc=$?
echo "end $(stamp)" >> "$R/$name.log"; echo "run rc $rc" >> "$R/$name.log"
echo "$(stamp) $name rc $rc"
if [ $rc -ne 0 ] || ! grep -q "newton 1:" "$R/$name.log"; then echo "$(stamp) OLD FAILED: $name (rc $rc); see $R/$name.log"; exit 1; fi
