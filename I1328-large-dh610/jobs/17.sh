# the smallest singular values against the last node before the light cone
for c in "30 st/d30_f.rts" "40 st/d40_31f.rts" "100 st/d100_dd.rts"; do set -- $c
for n in .9 .8,.9:x .7 .6 .5; do
case $n in .9) g=0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9;; .8*) g=0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8;; .7) g=0.1,0.2,0.3,0.4,0.5,0.6,0.7;; .6) g=0.1,0.2,0.3,0.4,0.5,0.6;; .5) g=0.1,0.2,0.3,0.4,0.5;; esac
s=st/n$1_${g##*.}.rts; bin/rtshoot-h regrid $2 $s --nodes=$g
echo "D $1 last 0.${g##*.}"; bin/rtshoot-h resid $s | tail -2
RAYON_NUM_THREADS=4 nice -n 10 bin/rtshoot-h sigma $s --prec=q --weak=40
done; done
