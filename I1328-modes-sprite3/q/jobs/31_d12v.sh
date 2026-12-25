beyn s2_d12_M48.rts 0.797,0,0.012,0.012,16,4 d12v_M48 -0.02,0.02
$HOME/ci_venv/bin/python real.py v_d12v_M48.bin
refine s2_d12_M48.rts v_d12v_M48.bin d12v_M48
$P kinds 2 s2_d12_M48.rts r_d12v_M48.bin r_d12v_M48.log --csv=d12.csv
echo "job done"
