#!/bin/zsh
# reruns the quick checks of the review of section 15 and writes one log each with its exit code in logs/summary.txt
export PATH=$HOME/venv/bin:$PATH OPENBLAS_NUM_THREADS=1
W=$HOME/w361box49rev; O=$HOME/out361box49rev; RAW=$HOME/raw361box49; L=$O/logs; mkdir -p $L; : > $L/summary.txt
cd $W/solver/inner_conv
run() { name=$1; shift; "$@" > $L/$name.log 2>&1; rc=$?; echo "$name rc=$rc  $(tail -n 1 $L/$name.log | cut -c1-150)" >> $L/summary.txt; }
OLD=$RAW/I361-box-lower2-macm3/old_program/nk_box_second.py
run diff_clean nice -n 10 python3 nk_box_49_diff.py $OLD nk_box_second.py
run diff_const nice -n 10 python3 nk_box_49_diff.py $OLD nk_box_second.py --mutate=const
run diff_guard nice -n 10 python3 nk_box_49_diff.py $OLD nk_box_second.py --mutate=guard
run check_clean nice -n 10 ./nk_box_49_check.sh $RAW --csv=data/nk_box_second.csv --table
for m in zraise drop moved endpoint dropterm kdeg disc; do run check_$m nice -n 10 ./nk_box_49_check.sh $RAW --mutate=$m; done
A=$RAW/I361-box-lower2-macm3/box_r6/interval_4_of_5.json; B=$RAW/I361-box49-dh610/interval_4_of_5.json
run repeat_clean nice -n 10 python3 nk_box_49_repeat.py $A $B
run repeat_shift nice -n 10 python3 nk_box_49_repeat.py $A $B --mutate=shift
S=$O/sample
run ratios_clean nice -n 10 python3 nk_box_49_ratios.py $S/s1.json $S/s2.json $S/s3.json $S/s4.json
run ratios_noinv nice -n 10 python3 nk_box_49_ratios.py $S/s4_noinv.json
P=$RAW/I361-box-second-macm3/centre.json.gz:$RAW/I361-box-lower-macm3/box_r0:4,$RAW/I361-box-lower-macm3/centre_r1.json.gz:$RAW/I361-box-lower-macm3/box_r1:7,$RAW/I361-box-lower-macm3/centre_r2b.json.gz:$RAW/I361-box-lower-macm3/box_r2b:17,$RAW/I361-box-lower-macm3/centre_r3b.json.gz:$RAW/I361-box-lower-macm3/box_r3b:4,$RAW/I361-box-lower2-macm3/centre_r3.json.gz:$RAW/I361-box-lower2-macm3/box_r4:16,$RAW/I361-box-lower2-macm3/centre_r4.json.gz:$RAW/I361-box-lower2-macm3/box_r5:2,$RAW/I361-box-lower2-macm3/centre_r5.json.gz:$RAW/I361-box-lower2-macm3/box_r6:5
run delta nice -n 10 python3 nk_box_second_delta.py --parts=$P
run delta_shift nice -n 10 python3 nk_box_second_delta.py --parts=$P --mutate=shift
cd $W
run lint_wrap python3 wrap_prose.py --since fc9f035c8
run lint_status python3 proof_status_lint.py
run lint_links python3 check_links.py
run lint_docindex python3 make_doc_index.py check
run lint_csv python3 check_csv_makers.py
(cd solver/proof && run lint_la python3 check_la_sites.py)
cat $L/summary.txt
