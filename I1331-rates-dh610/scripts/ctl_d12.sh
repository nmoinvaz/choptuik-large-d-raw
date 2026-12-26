cd /home/nathan/Source/out-1331rates
cp /home/nathan/Source/choptuik-1331rates/solver/rt/data/rt_modes.csv ctl_modes.csv
bash ell.sh states/s2_d12_M32.rts c12e1 0.31875 0.012 0.012 16 4 ctl_modes.csv
bash ell.sh states/s2_d12_M32.rts c12e2 0.46875 0.012 0.012 16 4 ctl_modes.csv
bash ell.sh states/s2_d12_M32.rts c12e3 0.64375 0.012 0.012 16 4 ctl_modes.csv
echo "ctl done $(date -u +%T)"
