# low8.sh: the eight smallest singular values one by one: solution 4 at D 8.5 and solution 3 at D 7, 64 points, both without --hold (the list prints every value when only few lie below --cut)
cd ~/Source/out-rt3start/hold4; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1; X=../rth_low
~/.local/bin/wait-arriba log --pattern "^END" --existing --interval 1s --timeout 30m ../build_hold.log > /dev/null 2>&1
B="--ks=400 --kc=200 --weak=170 --curve=1e-14 --tol=1e-7 --tau_c=1e-11 --pass=1e-6"
$X newton w8.5_64.rts low85.rts $B --cut=7e-3 --noise=1e-12,1e-20 --iter=2 > low85.log 2>&1; echo "END rc $?" >> low85.log
$X newton low85.rts low85b.rts $B --cut=1.5e-20 --noise=1e-12 --iter=1 > low85b.log 2>&1; echo "END rc $?" >> low85b.log
$X newton $1 low7.rts --kc=160 --ks=320 --weak=170 --cut=5e-14 --noise=1e-12 --iter=1 > low7.log 2>&1; echo "END rc $?" >> low7.log
