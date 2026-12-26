export PATH=/opt/homebrew/bin:$HOME/.cargo/bin:$HOME/.local/bin:$PATH
D=$HOME/Source/out-crates
wait-arriba log --pattern "all done" --existing --interval 10s --timeout 60m $D/logs/lad_pair2.log || exit 1
zsh $D/rtgs/b.sh > $D/logs/rtgs_b.log 2>&1
B=$D/rtgs/target/release/rtshoot
cd $D/rtgs/out || exit 1
export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1
for w in new old; do
  echo "== $w $(date -u +%H:%M:%S) load $(sysctl -n vm.loadavg)"
  if [ $w = old ]; then export GS_OLD=1 TC_OLD=1; fi
  /usr/bin/time -l nice -n 10 $B newton $D/rtgs/in/pre_3.01.rts $w.rts --kc=256 --ks=240 --weak=416 --fast=1 --iter=8 --noise=1e-12,1e-19,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 > $w.log 2>&1
  echo "rc $?"
done
echo "== end $(date -u +%H:%M:%S) load $(sysctl -n vm.loadavg)"
echo "all done"
