# h7.sh DIR EXE START OUT KC KS WEAK HOLD [OPTIONS]: a solve at fixed values of Delta, and the zero of the residual left (--hold, branch wip/i1326-lowd-hold)
cd $1; X=$2; I=$3; O=$4; export RAYON_NUM_THREADS=4 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; kc=$5; ks=$6; w=$7; h=$8; shift 8
echo "$X $(sha256sum $X 2>/dev/null | cut -c1-16) $I --kc=$kc --ks=$ks --weak=$w --hold=$h $*" > $O.log
$X newton $I $O.rts --kc=$kc --ks=$ks --weak=$w --hold=$h --tau_c=1e-8 --prior=1e-4 --pass=1e-4 --tol=1e-8 --cut=7e-3 --noise=1e-12,1e-16,1e-20,1e-24 --iter=20 "$@" >> $O.log 2>&1; echo "END rc $?" >> $O.log
