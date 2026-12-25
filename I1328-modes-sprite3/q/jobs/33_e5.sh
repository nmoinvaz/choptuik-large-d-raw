beyn e5_M64.rts 0.18,0,0.24,0.12,32,12 e5_M64 -0.15,0.15
$HOME/ci_venv/bin/python real.py v_e5_M64.bin
refine e5_M64.rts v_e5_M64.bin e5_M64
$P kinds 1 e5_M64.rts r_e5_M64.bin r_e5_M64.log --csv=near0.csv
echo "job done"
