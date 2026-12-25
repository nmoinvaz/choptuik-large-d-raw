cd ~/rtc; bash cmp.sh > cmp.log 2>&1
cd d3003; X=../new/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=7
for M in 48 64; do
  echo "== M $M products $(date -u +%T)"; $X modes solved_M$M.rts --vectors=v$M.bin; echo "rc $?"
done
for M in 48 64; do
  echo "== M $M refine $(date -u +%T)"; $X modes solved_M$M.rts --vectors=v$M.bin --refine=3 --out=r$M.bin; echo "rc $?"
done
echo "rates finished $(date -u +%T)"
