# bash p2.sh 1|3|4|J1
source ~/Source/out-1326n9/nenv.sh; O=$N/low; B=~/Source/out-1326law/best; export LADDER_THREADS=1
T() { perl -e 'alarm shift; exec @ARGV' "$@"; }
case $1 in
3) T 1500 $PY ladder_low.py walk $O/p3 3 17 130 0.035 200 80 50 30 22 20 18 16 14.2032 13 12 --from=$B/n3.txt;;
4) T 1500 $PY ladder_low.py walk $O/p4 4 17 130 0.029 200 80 50 40 34 28 24 20 16 14 12 --from=$B/n4.txt;;
J1) for c in "17 200 0.07" "17 130 0.1" "17 200 0.1" "25 130 0.07" "25 200 0.1"; do set -- $c
    for d in 12 8 6.5; do a=$O/p1/s1_D16_M17_J130_a0.07.txt,$O/p1/s1_D12_M17_J130_a0.07.txt
      case $d in 8) a=$O/p1/s1_D8_M17_J130_a0.07.txt;; 6.5) a=$O/p1/s1_D6.5_M17_J130_a0.07.txt;; 12) a=$O/p1/s1_D12_M17_J130_a0.07.txt;; esac
      T 600 $PY ladder_low.py walk $O/j1 1 $1 $2 $3 $d --from=$a; done; done;;
esac
echo DONE
