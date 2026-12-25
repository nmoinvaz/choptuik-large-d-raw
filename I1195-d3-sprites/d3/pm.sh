cd ~/w1195d3
B=solver/rt/shoot/target/quick/rtshoot; O=~/out1195d3/pm; mkdir -p $O
export RAYON_NUM_THREADS=6
W2=~/out1195d3/walk_eps2
declare -A SRC=( [0.01]=$W2/eps0.010472255750517648.rts [0.02]=$W2/eps0.02117225575051765.rts )
for e in 0.01 0.02; do
  $B regrid ${SRC[$e]} $O/base_$e.rts --M=96 --kc=160 --ks=160
  for sgn in "" "-"; do
    tag=${sgn}$e
    sed "3s/.*/eps ${sgn}$e 0.0/" $O/base_$e.rts > $O/start_$tag.rts
    echo "== eps $tag"; ( time nice -n 10 $B newton $O/start_$tag.rts $O/solved_$tag.rts --kc=160 --ks=160 --constraint=1e-3 --ends=dd ) > $O/log_$tag.txt 2>&1
    grep -E "Newton|SOLVED|rtshoot|real" $O/log_$tag.txt | cut -c1-260
  done
done
echo done
