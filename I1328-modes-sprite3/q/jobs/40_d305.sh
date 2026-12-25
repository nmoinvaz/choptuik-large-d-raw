for n in 24 32; do a=s1_d305_M$n
beyn $a.rts 1.05,0.25,1.1,0.6,64,24 $a
$HOME/ci_venv/bin/python real.py v_$a.bin
refine $a.rts v_$a.bin $a
$P kinds 1 $a.rts r_$a.bin r_$a.log --csv=d305.csv
m $a.rts --box=0.05,2.2,-0.02,0.52
done
$P lift s1_d305_M32.rts r_s1_d305_M32.bin s1_d305_M48.rts l_d305_M48.bin
$HOME/ci_venv/bin/python real.py l_d305_M48.bin
refine s1_d305_M48.rts l_d305_M48.bin s1_d305_M48
$P kinds 1 s1_d305_M48.rts r_s1_d305_M48.bin r_s1_d305_M48.log --csv=d305.csv
echo "job done"
