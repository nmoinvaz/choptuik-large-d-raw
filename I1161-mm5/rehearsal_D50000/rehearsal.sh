#!/usr/bin/env bash
# The D 50000 h15 hats rehearsal (README.md has the bars). Runs on mm5 at 10 threads; each step logs its exit code to run.log.
# Code: wip/i1161-hats 6aab31be (hp/patch_hats.py, hats_resid.py, hats_reconverge.py); kernel and form_s: hp 16166226.
set -u
HP=$HOME/Source/choptuik-nk/hp; SITE=$HOME/Source/site_A_d50k; PY=$HOME/venv-314/bin/python
LV=$HOME/Source/choptuik-large-d-raw; O=$LV/I1161-mm5/rehearsal_D50000; C=$HOME/Source/choptuik-i1161-hats/hp
D50=$LV/I1098-mm5/ladder/D50000; CSV=$HOME/Source/raw-i1161/I1161-mm5/refit_d100000.csv; TH=10
START=$D50/tail/release_ls_h13_D50000.0000.npz
log() { echo "$* $(date -u '+%Y-%m-%d %H:%M:%S')" >> $O/run.log; }
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
log "start; csv blob $(git hash-object $CSV), start blob $(git hash-object $START), scripts $(git hash-object $C/patch_hats.py $C/hats_resid.py $C/hats_reconverge.py | tr '\n' ' ')"
$PY $C/patch_hats.py $HP $START $O/h13_hat15.npz $CSV --k=15 --kind=heldout > $O/patch_hats.log 2>&1; r=$?
log "1 patch_hats rc $r ($(grep '^check' $O/patch_hats.log | cut -c1-200))"; [ $r = 0 ] || exit 1
$PY $C/hats_resid.py $HP $O/h13_hat15.npz 15 --threads=$TH > $O/resid_patched.log 2>&1; log "2 hats_resid (patched) rc $? $(cat $O/resid_patched.log)"
nice -n 10 timeout 30h $PY -u $C/hats_reconverge.py $HP $O/h13_hat15.npz $O/h13_hat15_rc.npz 15 --threads=$TH \
  --nk_pc=$D50/tail/release_ls_h13_D50000.0000_pc.npz --nk_log=$O/reconverge_nk.jsonl > $O/reconverge.log 2>&1; r=$?
log "3 hats_reconverge rc $r ($(grep '^hats_reconverge:' $O/reconverge.log | cut -c1-250))"; [ $r = 0 ] || exit 1
$PY $C/hats_resid.py $HP $O/h13_hat15_rc.npz 15 --threads=$TH > $O/resid_reconverged.log 2>&1; r=$?
FV=$(awk '/^target/{print $3}' $O/resid_reconverged.log); log "4 hats_resid (re-converged) rc $r $(cat $O/resid_reconverged.log)"
$PY -c "import sys; sys.exit(0 if float(sys.argv[1]) <= 1e-48 else 1)" "${FV:-1}" || { log "4 FAIL: |F| above 1e-48; stage not started"; exit 1; }
mkdir -p $O/stage15; cd $HP || exit 1
nice -n 10 timeout 40h $PY -u form_s.py release_ls $O/h13_hat15_rc.npz $O/stage15 --harm 15 --kmax 23 --jac_by 15:qq --res od --inner nk \
  --target nk --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads $TH --outer 2 --inner_chord 0 --commit 16166226 > $O/stage15/rls.log 2>&1
log "5 release_ls h15 rc $?"
echo "job rc done $(date -u '+%H:%M:%S')" >> $O/run.log
