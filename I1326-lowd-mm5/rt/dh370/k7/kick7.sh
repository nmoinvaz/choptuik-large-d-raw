# kick7.sh: solution 3 at D 7 on 64 points: starts with Delta off by 1e-5 both ways, along a coarse extrapolation; then along the weakest directions
cd ~/Source/out-rt3start/k7; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; P=~/Source/venv-1326k/bin/python; X=~/Source/out-rt3start/target/quick/rtshoot; R="--kc=160 --ks=320 --weak=170 --iter=8 --noise=1e-12,1e-16,1e-19,1e-22,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8"
~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 1s --timeout 1h ~/Source/out-rt3start/build.log > /dev/null 2>&1; sha256sum $X
$X predict pre_7.rts 6.4.rts 6.7.rts 7.3.rts --to=7 --by=1/D > pre_7.log 2>&1
for s in + -; do
  $P disp.py $X 7.rts pre_7.rts ${s}1e-5 start$s.rts > start$s.log 2>&1
  $X newton start$s.rts out$s.rts $R > out$s.log 2>&1; echo "END rc $?" >> out$s.log
done
for s in "" -; do $X newton 7.rts weak$s.rts $R --kick=${s}1e-4 > weak$s.log 2>&1; echo "END rc $?" >> weak$s.log; done
echo "END"
