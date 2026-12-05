#!/bin/bash
# #1098 (coordinator, 2026-11-28 20:00 UTC): patch_held.py's test on a known point, on dh370. D 8000's jump state (mm5,
# I1098-mm5/ladder/D8000/jump/jump_ks8600.npz, blob checked; its held harmonics 3e-9 to 4.4e-7 off D 8000's released
# values) with harmonics 5-13 set by a degree-3 fit in 1/n to the released M 32 states at D 3214, 4000, 4628 and 6666
# (2.5e-16 or better off D 8000's released values), then release_ls h5 and h7 with ladder_point2.sh's options (qd, od,
# tol 1e-36, tol_h 1e-30, ddelta 1, chord-free), 3 outer steps each at most, 6 threads, nice 10, timeout 8 h.
# Comparison: D 8000's own release (I1098-mm5/ladder/D8000/rls/rls.log): h5 took outer steps 5.20e-9, 2.27e-16 and
# the release check.
# Pass (written before the run): (1) h7's first harmonic-7 step at most 1e-12; (2) h7 released at its outer 1 check;
# (3) Delta after h7's release within 1e-15 of D 8000's final M 32 Delta (its rls13 state), since h9-h13 are held
# within 1e-16 of their released values. h5 may take as many outer steps as before: the patched state is not a
# converged held solution, so h5's first step carries second-order terms of the old held values' error.
# "job rc N" ends run.log.
#
#     TC=<raw commit> d8000ph_370.sh      (detached: systemd-run --user)
{
W=/home/nathan/Source/choptuik-large-d-1088a
LV=/home/nathan/Source/choptuik-large-d-raw-1088a-live
O=$LV/I1098-dh370/ladder/D8000ph
HP=$W/hp_y5555 SITE=$W/site_sky PY=/home/nathan/Source/choptuik-large-d-1082/.venv/bin/python COMMIT=f398e829
[ -n "$TC" ] || { echo "TC (the raw commit of the tools) is not set"; exit 1; }
mkdir -p $O/src $O/rls
git -C $LV fetch -q origin || exit 3
git -C $LV show $TC:I1098-mac-a/tools/patch_held.py > $O/patch_held.py
[ "$(git -C $LV hash-object --no-filters $O/patch_held.py)" = 8cd12793295e85293e34186642f9f10bcea6b242 ] || { echo "patch_held.py: blob differs"; exit 3; }
SRC=
for f in I1098-mm5/ladder/D3214/rls13/release_ls_h13_D3214.0000.npz I1098-mm5/ladder/D4000/rls13/release_ls_h13_D4000.0000.npz \
         I1098-dh610/ladder/D4628_x706/rls13/release_ls_h13_D4628.0000.npz I1098-dh610/ladder/D6666/rls13/release_ls_h13_D6666.0000.npz \
         I1098-mm5/ladder/D8000/rls13/release_ls_h13_D8000.0000.npz I1098-mm5/ladder/D8000/jump/jump_ks8600.npz; do
  q=$O/src/$(basename $f)
  git -C $LV show origin/main:$f > $q || exit 4
  [ "$(git -C $LV hash-object --no-filters $q)" = "$(git -C $LV rev-parse origin/main:$f)" ] || exit 4
  case $f in *D8000*) ;; *) SRC=$SRC${SRC:+,}$q;; esac
done
date -u "+start %Y-%m-%d %H:%M:%S UTC, D 8000's jump state with patched held harmonics, release_ls h5,h7, commit $COMMIT, tools raw $TC" > $O/run.log
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1 PYTHONPATH=$SITE
cd $HP || exit 1
PYTHONPATH=$SITE:$HP $PY $O/patch_held.py $HP $O/src/jump_ks8600.npz $O/jump_ks8600_ph.npz 3 $SRC \
  --truth=$O/src/release_ls_h13_D8000.0000.npz > $O/patch_held.log 2>&1
r=$?
echo "patch_held rc $r $(date -u +%H:%M:%S)" >> $O/run.log
[ $r = 0 ] || { echo "job rc 8 $(date -u +%H:%M:%S)" >> $O/run.log; exit 8; }
nice -n 10 timeout 8h $PY -u form_s.py release_ls $O/jump_ks8600_ph.npz $O/rls --harm 5,7 --kmax 13 --jac qd --res od \
  --tol 1e-36 --tol_h 1e-30 --ddelta 1 --threads 6 --outer 3 --inner_chord 0 --commit $COMMIT > $O/rls/rls.log 2>&1
r=$?
echo "rls h5,h7 rc $r $(date -u +%H:%M:%S)" >> $O/run.log
echo "job rc $r $(date -u +%H:%M:%S)" >> $O/run.log
exit $r
}
