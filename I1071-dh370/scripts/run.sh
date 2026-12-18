#!/bin/bash
# #1071's runner check of release_ls's ported NK options (README.md has the criteria, written before the runs).
# Two runs at a time, 2 threads each, nice 10; each run has its own timeout.
set -u
O=/home/nathan/Source/raw-1071/I1071-dh370
RAW=/home/nathan/Source/raw-1071
PY=/home/nathan/Source/venv-prab-M/bin/python
WM=/home/nathan/Source/t5-1071-main/hp   # main before the port (0333b700)
WP=/home/nathan/Source/t5-1071-port/hp   # main with the port (f159140c)
IN=$RAW/I1117-mm5/inputs/D1291_jump_s_D1291.0000.npz
OPTS="--harm 5 --kmax 13 --jac qd --res od --tol 1e-48 --tol_h 1e-60 --ddelta 1e-42 --threads 2 --inner_chord 0"
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
log() { echo "$(date -u '+%Y-%m-%d %H:%M:%S') $*" >> $O/run.log; }
mkdir -p $O/def_main $O/def_port $O/h5_B $O/h5_ctl
log "start; kernel $($PY -c 'import hpkernel; print(hpkernel.__file__)')"
(cd $WM && nice -n 10 timeout 3h $PY -u form_s.py release_ls $IN $O/def_main $OPTS --outer 1 > $O/def_main/rls.log 2>&1; echo $? > $O/def_main/rc) &
(cd $WP && nice -n 10 timeout 3h $PY -u form_s.py release_ls $IN $O/def_port $OPTS --outer 1 > $O/def_port/rls.log 2>&1; echo $? > $O/def_port/rc) &
wait
log "1: def_main rc $(cat $O/def_main/rc), def_port rc $(cat $O/def_port/rc)"
diff <(jq -c 'del(.s, .utc)' $O/def_main/release_ls.jsonl) <(jq -c 'del(.s, .utc)' $O/def_port/release_ls.jsonl) > $O/def_diff.txt 2>&1
log "1: jsonl diff rc $? ($(wc -l < $O/def_diff.txt) lines)"
(cd $WP && $PY form_s_nk.py bitcmp $O/def_main/release_ls_h5_D1291.0000.npz $O/def_port/release_ls_h5_D1291.0000.npz --expect same > $O/def_bitcmp.txt 2>&1)
log "1: bitcmp rc $? ($(tail -1 $O/def_bitcmp.txt))"
(cd $WP && nice -n 10 timeout 4h $PY -u form_s.py release_ls $IN $O/h5_B $OPTS --outer 8 --inner nk --target nk --nk_jvp diff > $O/h5_B/rls.log 2>&1; echo $? > $O/h5_B/rc) &
(cd $WP && nice -n 10 timeout 4h $PY -u form_s.py release_ls $IN $O/h5_ctl $OPTS --outer 8 --inner nk --target nk --nk_jvp diff --nk_mutate delta > $O/h5_ctl/rls.log 2>&1; echo $? > $O/h5_ctl/rc) &
wait
log "2-3: h5_B rc $(cat $O/h5_B/rc), h5_ctl rc $(cat $O/h5_ctl/rc)"
(cd $WP && $PY form_s_nk.py compare $RAW/I1117-mm5/h5_A $O/h5_B --harm 5 --tol 1e-48 --bar 1e-40 --out $O/compare_B.jsonl > $O/compare_B.txt 2>&1)
log "2: compare B rc $?"
(cd $WP && $PY form_s_nk.py compare $RAW/I1117-mm5/h5_A $O/h5_ctl --harm 5 --tol 1e-48 --bar 1e-40 --out $O/compare_ctl.jsonl > $O/compare_ctl.txt 2>&1)
log "3: compare control rc $?"
log "done"
