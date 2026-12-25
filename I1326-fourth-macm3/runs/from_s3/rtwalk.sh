#!/bin/bash
# rtwalk.sh "D D ..." : RT walk of the third solution; each D predicted in $Y (1/D) from the last $O states, then the cut Newton in double-double.
# A D that fails (rc != 0, or constraint above $C) is retried at the middle point in 1/D, up to 4 times.
cd /home/nathan/Source/out-1328s3/rtwalk; B=/home/nathan/Source/out-1328s3/rtwalk/rtshoot-n; ds=($1); h=walk.txt
export RAYON_NUM_THREADS=${T:-2}
good() { tail -4 $1 | grep -q '^rc 0' && awk -v c=${C:-1e-6} '/^stage/ {for (i = 1; i < NF; i++) if ($i == "constraint") x = $(i + 1) + 0; ok = ($0 ~ /done/)} END {exit !(x < c && ok)}' $1; }
point() {
    local d=$1 s=$(tail -n ${O:-4} $h | tr '\n' ' ')
    $B predict st/D${d}_p.rts $s --to=$d --by=${Y:-1/D} || return 1
    local src=st/D${d}_p.rts n=0
    : > log/D$d.log
    while [ $n -lt ${R:-3} ]; do
        { echo "$(date -u '+%F %T') newton D $d from $src"; nice -n 12 /usr/bin/time -f "%e s elapsed, peak %M KB" $B newton $src st/D${d}.rts --prec=d --weak=${W:-140} --iter=${I:-8} --cut=${S:-1e-2,1e-4,1e-6,1e-8,1e-10,1e-12,1e-14} --keep=st/D${d}_k.rts; echo "rc $? $(date -u +%T)"; } >> log/D$d.log 2>&1
        good log/D$d.log && break
        src=st/D${d}_c$n.rts; cp st/D${d}.rts $src; n=$((n + 1))
    done
    good log/D$d.log || return 1
    echo st/D$d.rts >> $h
}
for to in "${ds[@]}"; do
    d=$to k=0
    while :; do
        if point $d; then echo "$(date -u '+%F %T') solved $d"; [ $d = $to ] && break; d=$to
        else
            echo "$(date -u '+%F %T') failed $d"; k=$((k + 1)); [ $k -gt 4 ] && exit 1
            a=$(basename $(tail -1 $h) .rts | sed 's/^D//'); d=$(awk -v a=$a -v b=$d 'BEGIN {printf "%.8g", (a + b) / 2}')
        fi
    done
done
