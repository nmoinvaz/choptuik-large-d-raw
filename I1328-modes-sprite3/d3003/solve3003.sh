cd ~/rtc/d3003; X=./rtshoot_ref; export RAYON_NUM_THREADS=6
for M in 48 64; do
  echo "== M $M $(date -u +%T)"
  $X newton start_M$M.rts solved_M$M.rts; echo "newton rc $?"
  $X resid solved_M$M.rts | tail -2
done
echo "solves finished $(date -u +%T)"
