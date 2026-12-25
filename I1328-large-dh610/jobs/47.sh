cd ~/Source/out-1328d
J=4 ./build.sh z || exit 1
for d in 100 40.020065; do ./cut.sh z break_$d st/n_${d}_qd.rts st/break_$d.rts --prec=q --weak=40 --iter=1 --plan_tol=1e-42 --kt=50 --kc=90 --ks=90 --cut=1e-20 --chord=1e-90 --dirs=log/dirs_break_$d.csv; done
