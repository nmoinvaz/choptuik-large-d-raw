set -e
. $HOME/Source/out-1326y/run/env.sh
S=$OUT/s1
T locate $N3 --start=3.770595,1.128593 --from=$IN/seed/z2b.json --dir=$S/m3J --iters=0 > $S/m3J.out &
T tune $N5 --A=3.770595 --w=1.128593 --p=3.770595,1.128593,0.280366434017,0.010353512563,0.0157,0.001035 --out=$S/m5start.json --log=$S/m5start.log
wait
J=$($PY -I -c 'import re,sys; s=open(sys.argv[1]).read(); print(",".join(re.findall(r"[-+]?[0-9.]+e[-+]?[0-9]+|[-+]?[0-9]+\.[0-9]+", s.split("Jacobian")[1])))' $S/m3J.out)
echo "M=3 Jacobian at the second zero: $J"
T locate $N5 --start=3.770595,1.128593 --from=$S/m5start.json --J=$J --dir=$S/m5loc --iters=20 --cap=0.03 --tol=1e-7
