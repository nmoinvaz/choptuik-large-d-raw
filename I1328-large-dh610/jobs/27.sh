for d in 38.855379 37.28125 35.833229 34.40625 33.088922 30.464812 28.059543; do
  f=st/own_${d}_fine.rts; [ -s $f ] || f=st/own_${d}_qd.rts
  ./cut.sh k own_${d}_p50 $f st/own_${d}_p50.rts --prec=q --weak=4 --iter=3 --cut=1e-90 --last=1e-26 --plan_tol=1e-50 --kt=58 --kc=100 --ks=100
done
