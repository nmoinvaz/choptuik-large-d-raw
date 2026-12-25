$P lift s2/s2_d8_M24.rts bey/x_s2_d8_M24_0.bin s2/s2_d8_M32.rts bey/l_g8.bin
m s2/s2_d8_M32.rts --vectors=bey/l_g8.bin --refine=2 --out=bey/r_g8.bin > bey/r_g8.log 2>&1; cat bey/r_g8.log
$P kinds 2 s2/s2_d8_M32.rts bey/r_g8.bin bey/r_g8.log
