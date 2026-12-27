cd /home/nathan/Source/out-1331rates
for k in 1 2 3; do bash m48g.sh states/s2_d12_M32.rts states/s2_d12_M48.rts bey/r_c12e$k.bin c12m$k 2; done
echo C1248DONE $(date -u +%T)
