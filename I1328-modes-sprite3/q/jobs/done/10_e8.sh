$HOME/ci_venv/bin/python real.py v_e8_M64.bin
refine e8_M64.rts v_e8_M64.bin e8_M64
$P kinds 1 e8_M64.rts r_e8_M64.bin r_e8_M64.log --csv=near0.csv
echo "job done"
