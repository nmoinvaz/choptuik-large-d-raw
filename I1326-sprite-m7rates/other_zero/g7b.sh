cd ~/g7/solver/inner_pert || exit 1
P="nice -n 12 $HOME/venv/bin/python growth_mp.py det 7"; O=$HOME/g7b; Z=$O/zero7_r009last.json
o="--prec=192 --p=120"
$P "1.998382007954662,0" $o --zero=$Z --out=$O/real0.json > $O/real0.out 2>&1 &
$P "1.998482007954662,0" $o --zero=$Z --out=$O/real1.json > $O/real1.out 2>&1 &
$P "2.2101233975,1.1834544886" $o --zero=$Z --out=$O/pair0.json > $O/pair0.out 2>&1 &
$P "2.2102233975,1.1834544886" $o --zero=$Z --out=$O/pair1.json > $O/pair1.out 2>&1 &
wait; echo "done $(date -u +%H:%M)" > $O/done.txt
