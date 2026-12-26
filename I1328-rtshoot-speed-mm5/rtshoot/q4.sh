export PATH=/opt/homebrew/bin:$HOME/.cargo/bin:$HOME/.local/bin:$PATH
D=$HOME/Source/out-crates
wait-arriba log --pattern "^all done" --existing --interval 5s --timeout 60m $D/logs/rtgs_q.log || exit 1
cd $D/rtgs/prodsrc/shoot || exit 1
export CARGO_BUILD_JOBS=2 RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$D/rtgs/target2
date -u
/usr/bin/time -l nice -n 10 cargo build --release > $D/logs/rtgs_b4.log 2>&1 || exit 1
cd $D/rtgs/out || exit 1
export VECLIB_MAXIMUM_THREADS=1
for n in 4 8; do
  echo "== product, $n threads $(date -u +%H:%M:%S) load $(sysctl -n vm.loadavg)"
  RAYON_NUM_THREADS=$n /usr/bin/time -l nice -n 10 $D/rtgs/target2/release/rtshoot newton $D/rtgs/in/pre_3.01.rts product$n.rts --kc=256 --ks=240 --weak=416 --fast=1 --iter=8 --noise=1e-12,1e-19,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 > product$n.log 2>&1
  echo "rc $?"
done
echo "== end $(date -u +%H:%M:%S) load $(sysctl -n vm.loadavg)"
echo "all done"
