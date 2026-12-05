#!/bin/bash
# #1098 (coordinator, 2026-11-29): D 10000's M 48 tail on dh170 with far_point2.sh's tail patch and #1117's
# Newton-Krylov releases, neither of which far_point.sh v1 (unit i1098-d10000) has. Once v1's rls13 stage logs
# "rls h13 rc", this script stops that unit, then:
#   1. resample_m.py: the released M 32 h13 state to M 48;
#   2. patch_held2.py: harmonics 13-21 from a degree-3 fit to the four ladder records' h23 states (far_point2.sh's
#      sources and blobs);
#   3. the tail h13..h23 by release_ls with --inner nk --target nk (as resume_tail_nk.sh), cap 40 h;
#   4. kmax_rule.py, then kstar_stage.sh under hold_timeouts.sh, as far_point2.sh.
# HP is a checkout of wip/i1117-nk-fastmul7 (16166226) over the run's own kernel site_sky (f398e829), whose Rust
# differs from c21ba40d's only in horizon_mob's B_0 split, so the tail runs on the kernel of its M 32 stages. The
# tools come from raw commit 59da1c568 (far_point2.sh's), blob-checked.
#     HP= SITE= PY= d10000_tailnk_170.sh      (detached: systemd-run --user)
{
L=/home/nathan/Source/choptuik-large-d-raw-1088a-live/I1098-dh170/ladder/D10000
LV=/home/nathan/Source/choptuik-large-d-raw-1088a-live
O=$L/tail_nk; T=$O/tools; TH=8; DF=10000.0000; COMMIT=16166226; TC=59da1c568
[ -n "$HP" ] && [ -n "$SITE" ] && [ -n "$PY" ] || { echo "usage: HP= SITE= PY= d10000_tailnk_170.sh"; exit 1; }
[ "$(git -C $HP rev-parse HEAD | cut -c1-8)" = $COMMIT ] || { echo "HP is not at $COMMIT"; exit 1; }
mkdir -p $T $O/src
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
fin() { log "job rc $1"; exit $1; }
git -C $LV fetch -q origin || exit 3
for f in resample_m.py:4de5c3174ad1bad3a5a311f909db9d3ecec64b5b patch_held2.py:ed6e5b84de0fc6b591771caa733a36787439af3e \
         kmax_rule.py:196f12a553edce9651fef58ef90353f3c7fb49b4 kstar_stage.sh:6d29dfc0225a2eff0be932cb849e656c190a0b6e \
         hold_timeouts.sh:b9a711cad555836b1887162281073b955c42ce21; do
  q=$T/${f%%:*}
  [ -s $q ] || git -C $LV show $TC:I1098-mac-a/tools/${f%%:*} > $q
  [ "$(git -C $LV hash-object --no-filters $q)" = "${f#*:}" ] || { echo "tool ${f%%:*}: blob differs"; exit 4; }
done
TSRC=
for f in I1098-mac-a/ladder_records/D4628/release_ls_h23_D4628.0000.npz:717aea659cf86342e977fd1f04ab4bedb6f77845 \
         I1098-mac-a/ladder_records/D5555/release_ls_h23_D5555.0000.npz:b2c8e15cf2f068e7457e2ff89e30831cfa488384 \
         I1098-mac-a/ladder_records/D6666/release_ls_h23_D6666.0000.npz:7d0da2d3a50ea8a1b34fef4342d4385f2d38237e \
         I1098-mac-a/ladder_records/D8000/release_ls_h23_D8000.0000.npz:39e7a5da07e48e5529364e19ba03078d74c9e60d; do
  p=${f%%:*}; q=$O/src/$(basename $p)
  [ -s $q ] || git -C $LV show origin/main:$p > $q
  [ "$(git -C $LV hash-object --no-filters $q)" = "${f#*:}" ] || { echo "tail source $p: blob differs"; exit 4; }
  TSRC=$TSRC${TSRC:+,}$q
done
log "start $(date -u '+%Y-%m-%d'): waiting for v1's 'rls h13 rc' line; HP $HP ($COMMIT), SITE $SITE, threads $TH, tools raw $TC"
while ! grep -q "^rls h13 rc" $L/run.log; do sleep 60; done
systemctl --user stop i1098-d10000
log "v1 (unit i1098-d10000) stopped after its line '$(grep '^rls h13 rc' $L/run.log | tail -1)'"
R13=$L/rls13/release_ls_h13_D$DF.npz
[ -s $R13 ] || fin 4
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
TS=$O/h13_M48_ph.npz
FIN=$O/release_ls_h23_D$DF.npz
cd $HP || fin 1
if [ ! -s $FIN ]; then
  [ -s $O/h13_M48.npz ] || PYTHONPATH=$SITE:$HP $PY $T/resample_m.py $R13 $O/h13_M48.npz 48 > $O/resample.log 2>&1 || fin 5
  log "resampled to M 48 ($(tail -1 $O/resample.log | cut -c1-160))"
  if [ ! -s $TS ]; then
    PYTHONPATH=$SITE:$HP $PY $T/patch_held2.py $HP $O/h13_M48.npz $TS 3 $TSRC --harms=13,15,17,19,21 > $O/patch_held.log 2>&1
    log "tail patch_held rc $? ($(grep '^check' $O/patch_held.log))"
  fi
  [ -s $TS ] || fin 9
  PYTHONPATH=$SITE nice -n 10 timeout 40h $PY -u form_s.py release_ls $TS $O --harm 13,15,17,19,21,23 --kmax 23 \
    --jac_by 13:qq,15:qq,17:qq,19:qq,21:qq,23:qq --res od --inner nk --target nk --tol 1e-48 --tol_h 1e-44 \
    --ddelta 1e-25 --threads $TH --outer 8 --inner_chord 0 --commit $COMMIT > $O/rls.log 2>&1
  log "tail rc $?"
fi
[ -s $FIN ] || fin 7
$PY $T/kmax_rule.py $O/release_ls.jsonl > $O/kmax_rule.log 2>&1
log "kmax_rule rc $? ($(tail -1 $O/kmax_rule.log))"
bash $T/hold_timeouts.sh $O 144000 $O/hold_timeouts.log &
HP=$HP SITE=$SITE PY=$PY EXTRA= INNER_CHORD=0 COMMIT=$COMMIT bash $T/kstar_stage.sh $O $O/kstar $TH
r=$?
log "kstar rc $r"
fin $r
}
