source ~/Source/out-1326n9/nenv.sh; O=$N/low; mkdir -p $O; B=~/Source/out-1326law/best
echo "- F22 $(date -u '+%F %R') pilot down in D (M 17 J 130 a .07): 2-30 s a solve; solution 1 within 1e-8 of the grid at D 12, D 8 and 6.5 need J past 200; 3 at D 20 within 1e-5, at D 14 worse than 1e-4; 4 at D 28 within 1e-6. Stop: four halvings, or 25 minutes a solution." >> $N/../forecast.md
T() { perl -e 'alarm shift; exec @ARGV' "$@"; }
T 1500 $PY ladder_low.py walk $O/p1 1 17 130 0.07 200 80 50 30 22 16 12 10 8 6.5 --from=$B/n1.txt
echo DONE
