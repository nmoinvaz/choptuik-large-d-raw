a=s2/s2_d12_M32.rts; b=s2/s2_d12_M48.rts
i=0; for e in 0.31875,0,0.012,0.012,16,4 0.46875,0,0.012,0.012,16,4 0.64375,0,0.012,0.012,16,4 0.8,0,0.016,0.012,16,5; do i=$((i+1))
beyn $a $e d12e${i}_M32 -0.02,0.02
refine $a bey/v_d12e${i}_M32.bin d12e${i}_M32
$P kinds 2 $a bey/r_d12e${i}_M32.bin bey/r_d12e${i}_M32.log --csv=d12.csv
done
for i in 1 2 3 4; do
$P lift $a bey/r_d12e${i}_M32.bin $b bey/l_d12e${i}_M48.bin
refine $b bey/l_d12e${i}_M48.bin d12e${i}_M48
$P kinds 2 $b bey/r_d12e${i}_M48.bin bey/r_d12e${i}_M48.log --csv=d12.csv
done
echo "job done"
