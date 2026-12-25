cd ~/rtc/d3003; X=../new/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=8
echo "== M 96 $(date -u +%T)"; $X modes s3003_M96.rts --vectors=v96.bin --refine=2 --out=r96.bin; echo "rc $?"
echo "== M 48 others $(date -u +%T)"; $X modes solved_M48.rts --vectors=z48.bin --refine=3 --out=zr48.bin; echo "rc $?"
echo "== M 48 box $(date -u +%T)"; $X modes solved_M48.rts --box=0.05,2.5,-0.02,0.52; echo "rc $?"
echo "more finished $(date -u +%T)"
