$P lift e8_M64.rts r_e8_M64.bin e8_M96.rts l_e8_M96.bin
refine e8_M96.rts l_e8_M96.bin e8_M96 2
$P kinds 1 e8_M96.rts r_e8_M96.bin r_e8_M96.log --csv=near0.csv
echo "job done"
