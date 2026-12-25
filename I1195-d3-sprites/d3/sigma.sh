cd ~/w1195d3/solver/rt/shoot
export RAYON_NUM_THREADS=6
H=~/out1195d3
run() { echo "== $1 kc $2"; nice -n 10 target/quick/examples/sigma_min $1 --kc=$2 --ks=160 --iters=12 2>&1 | tail -3; }
run $H/w/W3.003.rts 80
run $H/states/e0292_M128.rts 160
run $H/walk_eps2/eps0.008872255750517647.rts 160
run $H/walk_eps2/eps0.006022255750517647.rts 160
run $H/n02/eps0.0046722557505176465.rts 240
run $H/walk_eps3/eps0.0034722557505176468.rts 240
run $H/walk_eps3/eps0.0029222557505176466.rts 240
run $H/walk_eps3/eps0.0026242557505176465.rts 240
echo done
