cd ~/Source/choptuik-1328d/solver/rt/shoot
( export PATH=$HOME/.cargo/bin:$PATH RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-1328d/target-main; nice -n 10 cargo build --profile quick -j 4 --features few-sizes && cp $CARGO_TARGET_DIR/quick/rtshoot ~/Source/out-1328d/bin/rtshoot-s ) || exit 1
cd ~/Source/out-1328d
./cut.sh s s_40.020065_qd st/w_40.020065_qd.rts st/s_40.020065_qd.rts --prec=q --chord=1 --weak=60 --iter=4 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-20,1e-36 --dirs=log/dirs_s_40.020065.csv
./walk5.sh s n "42.180364 45.634923 47.740642 49.406905 51.691398 53.741398 55.972648 58.52882 60.93043 63.70336 66.238695 69.314901 72 75 78 82 86 90 95 100"
