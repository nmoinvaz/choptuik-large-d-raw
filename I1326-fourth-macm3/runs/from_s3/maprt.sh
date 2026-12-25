#!/bin/bash
# maprt.sh "D D ..." : each D's form S kf 13 M 32 state (walk13*) mapped to RT at M 48, then the cut Newton in double-double (retried from its own output up to $R times)
cd /home/nathan/Source/out-1328s3/rtwalk; B=/home/nathan/Source/out-1328s3/rtwalk/rtshoot-n; RAW=/home/nathan/Source/raw-1328s3/I1326-third-dh610
export RAYON_NUM_THREADS=${T:-2} OPENBLAS_NUM_THREADS=1 PYTHONPATH=/home/nathan/Source/choptuik-1328s3/solver/rt:/home/nathan/Source/choptuik-1328s3/hp:/home/nathan/Source/choptuik-1328s3/hp/modecount_cx/build
PY=/home/nathan/Source/venv-1326n/bin/python; M=${M:-48}
good() { tail -4 $1 | grep -q '^rc 0' && awk -v c=${C:-1e-6} '/^stage/ {for (i = 1; i < NF; i++) if ($i == "constraint") x = $(i + 1) + 0; ok = ($0 ~ /done/)} END {exit !(x < c && ok)}' $1; }
for d in $1; do
    s=$(ls $RAW/walk13*/D$d/jump_s_D$d.npz 2>/dev/null | tail -1)
    [ -z "$s" ] && { echo "$(date -u '+%F %T') no state for $d"; continue; }
    $PY ../rtmap/second_low.py convert $s st/A$d.npz > log/map$d.log 2>&1 && $PY ../rtmap/rt_shoot_map.py st/A$d.npz st/m$d.rts --M=$M >> log/map$d.log 2>&1 || { echo "map failed $d"; continue; }
    src=st/m$d.rts; n=0; : > log/D$d.log
    while [ $n -lt ${R:-3} ]; do
        { echo "$(date -u '+%F %T') newton D $d from $src"; nice -n 12 /usr/bin/time -f "%e s elapsed, peak %M KB" $B newton $src st/D$d.rts --prec=d --weak=${W:-140} --iter=${I:-12} --cut=${S:-1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14} --keep=st/D${d}_k.rts; echo "rc $? $(date -u +%T)"; } >> log/D$d.log 2>&1
        good log/D$d.log && break
        src=st/D${d}_c$n.rts; cp st/D$d.rts $src; n=$((n + 1))
    done
    if good log/D$d.log; then echo "$(date -u '+%F %T') solved $d"; else echo "$(date -u '+%F %T') failed $d"; fi
done
