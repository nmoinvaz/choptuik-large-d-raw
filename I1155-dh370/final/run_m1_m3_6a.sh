#!/bin/bash
# M = 1 and M = 3 boxes with the guards, then lemma 6a(3) and 6a(5) with --save-B (from solver/proof/)
RAW=/home/nathan/Source/choptuik-large-d-raw/I1155-dh370/final
RAWREPO=/home/nathan/Source/choptuik-large-d-raw
PY=/home/nathan/Source/venv-i800/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
date -u '+%F %T start'
nice -n 10 $PY -u certify_M2.py box 1 --chart=data/A_M2_chart_M1.json --h=1e-6 --w=0 --out=$RAW/A_M2_box_M1_1e-6.json --log=$RAW/A_M2_box_M1_1e-6.log; echo "M1 box exit $?"
nice -n 10 $PY certify_M2.py krawczyk --box=$RAW/A_M2_box_M1_1e-6.json --shrink --reference=thmA1 > $RAW/krawczyk_M1_1e-6.log 2>&1; echo "M1 krawczyk exit $?"
nice -n 10 $PY certify_M2.py controls --box=$RAW/A_M2_box_M1_1e-6.json > $RAW/controls_M1_1e-6.log 2>&1; echo "M1 controls exit $?"
nice -n 10 $PY certify_M_recheck.py $RAW/A_M2_box_M1_1e-6.json > $RAW/recheck_M1_1e-6.log 2>&1; echo "M1 recheck exit $?"
nice -n 10 $PY -u certify_M2.py box 3 --chart=data/A_M2_chart_M3.json --h=1e-8 --w=1e-13 --out=$RAW/A_M2_box_M3_1e-8.json --log=$RAW/A_M2_box_M3_1e-8.log; echo "M3 box exit $?"
nice -n 10 $PY certify_M2.py krawczyk --box=$RAW/A_M2_box_M3_1e-8.json --shrink --reference=AM3 > $RAW/krawczyk_M3_1e-8.log 2>&1; echo "M3 krawczyk exit $?"
nice -n 10 $PY certify_M2.py controls --box=$RAW/A_M2_box_M3_1e-8.json > $RAW/controls_M3_1e-8.log 2>&1; echo "M3 controls exit $?"
nice -n 10 $PY certify_M2.py d2check --box=$RAW/A_M2_box_M3_1e-8.json --fd=data/A_M2_fd_M3.json > $RAW/d2check_M3_1e-8.log 2>&1; echo "M3 d2check exit $?"
nice -n 10 $PY certify_M_recheck.py $RAW/A_M2_box_M3_1e-8.json > $RAW/recheck_M3_1e-8.log 2>&1; echo "M3 recheck exit $?"
# lemma 6a(5) at p^ (the input of I103/I184), then its controls from the saved B
P5=$($PY -c "import json,sys; print(','.join(json.load(open('$RAWREPO/I103-macm3/A_M2_6a_M5_sub1e-18.json'))['p']))")
J5="$PY lemma6_jump_M.py --M=5 --box=$RAWREPO/I103-macm3/A_M2_6a_M5_sub1e-18.json --x=$P5 --rp=0.08 --k=20"
nice -n 10 $J5 --save-B=$RAW/B_M5_sub1e-18_phat.json --json=$RAW/lemma6a_M5_sub1e-18_phat.json > $RAW/lemma6a_M5_phat.log 2>&1; echo "6a(5) exit $?"
for mu in partial coords; do nice -n 10 $J5 --load-B=$RAW/B_M5_sub1e-18_phat.json --mutate=$mu > $RAW/lemma6a_M5_phat_$mu.log 2>&1; echo "6a(5) $mu exit $?"; done
nice -n 10 $J5 --mutate=swap > $RAW/lemma6a_M5_phat_swap.log 2>&1; echo "6a(5) swap exit $?"
# lemma 6a(3) at the certificate's box (the stored input), 17 min
nice -n 10 $PY lemma6_jump_M.py --M=3 --box=data/A_M_6a_M3_1e-10_in.json --save-B=$RAW/B_M3.json --json=$RAW/lemma6a_M3_cert.json > $RAW/lemma6a_M3_cert.log 2>&1; echo "6a(3) exit $?"
for mu in partial coords; do nice -n 10 $PY lemma6_jump_M.py --M=3 --box=data/A_M_6a_M3_1e-10_in.json --load-B=$RAW/B_M3.json --mutate=$mu > $RAW/lemma6a_M3_cert_$mu.log 2>&1; echo "6a(3) $mu exit $?"; done
date -u '+%F %T end'
