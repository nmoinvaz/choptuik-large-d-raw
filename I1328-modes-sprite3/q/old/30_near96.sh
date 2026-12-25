for f in e8 e5; do
$P lift ${f}_M64.rts r_${f}_M64.bin ${f}_M96.rts l_${f}_M96.bin
refine ${f}_M96.rts l_${f}_M96.bin ${f}_M96 2
$P kinds 1 ${f}_M96.rts r_${f}_M96.bin r_${f}_M96.log --csv=near0.csv
done
echo "job done"
