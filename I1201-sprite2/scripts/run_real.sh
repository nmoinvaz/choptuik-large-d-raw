#!/bin/bash
# R4: real-data runs of part2.py and the decisive-D runs on a table, up to 4 jobs at once (nice 10).  run_real.sh TABLE OUTDIR [extra-grid-on|off]
source ~/venv/bin/activate
TABLE=$1; OUT=$2; WP=${3:-on}
mkdir -p "$OUT"
export LOWD_TABLE=$TABLE
P=~/w1201b/solver/lowd_law/part2.py
{
for m in C R S; do echo "real_$m real --errmodel $m"; done
if [ "$WP" = on ]; then
for w in 0.05 0.1; do for ex in 0.01 0.009 0.008 0.0075 0.007 0.006 0.005 0.004 0.003 0.002; do
  echo "wp_${w}_${ex} withpoint --window $w --errmodel C --nreal 300 --eps_x $ex"
done; done
fi
for w in 0.05 0.1 0.2 0.4 0.7; do echo "extra_${w}_C extra --window $w --errmodel C --nreal 100"; done
for mu in swap noerr sigpow:0:1e-3 sigpow:1:1e-6 sigpow:-1:1e-6; do
  f=real_C_mut_$(echo $mu | tr ':' '_')
  if [ "$mu" = swap ] || [ "$mu" = noerr ]; then echo "$f real --errmodel C --windows 0.05,0.1 --mutate $mu"; else echo "$f real --errmodel C --mutate $mu"; fi
done
} | xargs -P 4 -L 1 bash -c 'f=$0; [ -s '"$OUT"'/$f.json ] || { nice -n 10 python -B '"$P"' "$@" --out '"$OUT"'/$f.json > '"$OUT"'/$f.log 2>&1; echo "$f exit $?" >> '"$OUT"'/exit_codes.txt; }'
for w in 0.05; do for m in C R S; do [ -s "$OUT/pprofile_${w}_$m.json" ] || { nice -n 10 python -B ~/w1201b/solver/lowd_law/p2_pprofile.py $w $m "$OUT" > "$OUT/pprofile_${w}_$m.log" 2>&1; echo "pprofile_${w}_$m exit $?" >> "$OUT/exit_codes.txt"; }; done; done
[ -s "$OUT/pprofile_0.1_C.json" ] || { nice -n 10 python -B ~/w1201b/solver/lowd_law/p2_pprofile.py 0.1 C "$OUT" > "$OUT/pprofile_0.1_C.log" 2>&1; echo "pprofile_0.1_C exit $?" >> "$OUT/exit_codes.txt"; }
echo done > "$OUT/DONE"
