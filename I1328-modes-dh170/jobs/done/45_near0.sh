base64 -d near0.b64 | tar xzf - 2>/dev/null
for f in e8 e5; do a=near0/${f}_M64.rts; t=${f}_M64
beyn $a 0.18,0,0.24,0.12,32,12 $t -0.15,0.15
refine $a bey/v_$t.bin $t
$P kinds 1 $a bey/r_$t.bin bey/r_$t.log --csv=near0.csv
done
echo "M 64 done"
for f in e8 e5; do a=near0/${f}_M64.rts; b=near0/${f}_M96.rts; t=${f}_M96
$P lift $a bey/r_${f}_M64.bin $b bey/l_$t.bin
refine $b bey/l_$t.bin $t
$P kinds 1 $b bey/r_$t.bin bey/r_$t.log --csv=near0.csv
done
echo "job done"
