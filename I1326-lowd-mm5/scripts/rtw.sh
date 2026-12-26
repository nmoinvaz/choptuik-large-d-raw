# rtw.sh DIR THREADS WEAK D...: solve each D from the six lowest states of DIR (extrapolated in 1/D), with the constraint in the weak directions
cd ~/Source/out-rt3low; export VECLIB_MAXIMUM_THREADS=1 PATH=$HOME/.local/bin:/opt/homebrew/bin:$PATH
W=$1; T=$2; K=$3; shift 3; L=$W/walk.log; echo "start $(date -u +%T) $*" >> $L
for D in "$@"; do
 F=$(ls $W | grep "^[0-9.]*\.rts$" | sed 's/\.rts$//' | sort -g | head -6 | sed "s#^#$W/#; s#\$#.rts#" | tr '\n' ' ')
 t0=$(date +%s); ./rtq2 predict $W/pre_$D.rts $F --to=$D --by=1/D > $W/pre_$D.log 2>&1 || { echo "predict failed $D" >> $L; break; }
 RAYON_NUM_THREADS=$T nice -n 8 ./rtq2 newton $W/pre_$D.rts $W/new_$D.rts --kc=120 --ks=240 --weak=$K --iter=5 --noise=1e-12,1e-16,1e-19,1e-22 --tau_c=1e-10 --pass=1e-8 --tol=1e-8 ${MORE:-} > $W/$D.log 2>&1; r=$?
 echo "D $D rc $r $(date -u +%T) $(($(date +%s)-t0)) s, predicted $(tail -1 $W/pre_$D.log | grep -o 'Delta [0-9.]*' | cut -c1-24); $(tail -1 $W/$D.log | sed 's/(Delta.s error by the rows \([^;]*\);.*) D/rows \1 D/' | cut -c1-230)" >> $L
 [ $r = 0 ] || { echo "stopped at $D" >> $L; break; }
 mv $W/new_$D.rts $W/$D.rts
done
echo "END $(date -u +%T)" >> $L
