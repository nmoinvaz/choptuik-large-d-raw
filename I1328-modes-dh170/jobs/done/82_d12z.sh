m s2/s2_d12_M32.rts --vectors=bey/r_s2_d12_M32.bin --refine=2 --out=bey/q_s2_d12_M32.bin > bey/q_s2_d12_M32.log 2>&1; cat bey/q_s2_d12_M32.log
$P kinds 2 s2/s2_d12_M32.rts bey/q_s2_d12_M32.bin bey/q_s2_d12_M32.log --csv=d12z.csv
$P lift s2/s2_d12_M32.rts bey/q_s2_d12_M32.bin s2/s2_d12_M48.rts bey/l2_d12_M48.bin
m s2/s2_d12_M48.rts --vectors=bey/l2_d12_M48.bin --refine=3 --out=bey/q_d12_M48.bin > bey/q_d12_M48.log 2>&1; cat bey/q_d12_M48.log
$P kinds 2 s2/s2_d12_M48.rts bey/q_d12_M48.bin bey/q_d12_M48.log --csv=d12z.csv
echo "job done"
