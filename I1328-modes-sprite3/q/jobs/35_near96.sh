$P lift e5_M64.rts r_e5_M64.bin e5_M96.rts l_e5_M96.bin
refine e5_M96.rts l_e5_M96.bin e5_M96 2
$P kinds 1 e5_M96.rts r_e5_M96.bin r_e5_M96.log --csv=near0.csv
echo "job done"
