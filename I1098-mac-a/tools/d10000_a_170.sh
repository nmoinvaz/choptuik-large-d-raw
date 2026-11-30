#!/bin/bash
# #1098 (coordinator, 2026-11-29): D 10000 on dh170 moved from the fastmul6 wheel (site_sky) to a fastmul7 kernel.
# Under site_sky, h13's outer step 1 did not converge: its harmonic-13 step grew (4.35e-16 at outer 0, 7.38e-16 at
# outer 1), and its line search rejected lam 1, 0.5 and 0.25, the trial |F| falling about linearly with lam toward
# outer 0's 3.66e-48. A residual that the Jacobian does not match does that. fastmul6's horizon split carries an offset
# that fastmul7 removes (1.7e-60 at D 300, I1098-dh610/mpcheck), and D 20000's h13 on fastmul7 reached |F| 1.28e-65.
# This script tests that by going on with fastmul7:
#   1. it stops v1 (unit i1098-d10000) and the old tail waiter (i1098-d10000nk), which would have run the tail on
#      site_sky;
#   2. it builds hp at f91c9c1e (d40a9c62's Rust over multidouble test/inline-relax A, 1613695a: 5.2.0's tiling with
#      forced inlining relaxed, bit-identical to the forced build on every call #1122 checked) with the low-memory
#      recipe and target-cpu=native, into site_A170;
#   3. it resumes h13 from v1's saved outer-0 state (rls13/release_ls_h13_D10000.0000_step.npz) by Newton-Krylov into
#      rls13a, with far_point2.sh's options;
#   4. it runs d10000_tailnk_170.sh's stages from that release: resample to M 48, patch_held2 for harmonics 13-21, the
#      Newton-Krylov tail h13..h23 (40 h), kmax_rule.py, then kstar_stage.sh under hold_timeouts.sh, into tail_a.
# Stop rules: release_ls's own. If h13 still fails to converge on fastmul7, the hypothesis is wrong; the job ends at
# rls13a and reports.
#     HP= PY= d10000_a_170.sh      (HP: the NK checkout at 16166226; detached: systemd-run --user)
{
L=/home/nathan/Source/choptuik-large-d-raw-1088a-live/I1098-dh170/ladder/D10000
LV=/home/nathan/Source/choptuik-large-d-raw-1088a-live
G=/home/nathan/Source/choptuik-large-d; WT=/home/nathan/Source/i1098-hpA; SITE=/home/nathan/Source/site_A170
O=$L/tail_a; R3=$L/rls13a; T=$O/tools; TH=8; DF=10000.0000; COMMIT=16166226; TC=59da1c568
[ -n "$HP" ] && [ -n "$PY" ] || { echo "usage: HP= PY= d10000_a_170.sh"; exit 1; }
[ "$(git -C $HP rev-parse HEAD | cut -c1-8)" = $COMMIT ] || { echo "HP is not at $COMMIT"; exit 1; }
mkdir -p $T $O/src $R3
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/run.log; }
fin() { log "job rc $1"; exit $1; }
log "start $(date -u '+%Y-%m-%d'): fastmul7 kernel A for D 10000's h13 and tail; HP $HP ($COMMIT), threads $TH"
systemctl --user stop i1098-d10000nk i1098-d10000
log "v1 (i1098-d10000) and the old tail waiter (i1098-d10000nk) stopped: $(systemctl --user is-active i1098-d10000 i1098-d10000nk | tr '\n' ' ')"
if [ ! -s $SITE/hpkernel/__init__.py ]; then
  [ -d $WT ] || git -C $G worktree add -q --detach $WT f91c9c1e || fin 2
  [ "$(git -C $WT rev-parse HEAD | cut -c1-8)" = f91c9c1e ] || fin 2
  ( cd $WT/hp && CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=8 \
      RUSTFLAGS="-C target-cpu=native" /usr/bin/time -v nice -n 10 $PY -m maturin build --release -i $PY --out $WT/dist ) \
      > $O/build.log 2>&1 || fin 2
  $PY -m pip install --no-deps --target $SITE $WT/dist/hpkernel-*.whl > $O/install.log 2>&1 || fin 2
  log "built hp f91c9c1e: $(grep -E 'Elapsed|Maximum resident' $O/build.log | tr -s ' ' | tr '\n' ';')"
fi
IM=$(cd /tmp && PYTHONPATH=$SITE $PY -c "import hpkernel, multidouble; from multidouble import od_add_dd, od_axpy; print(hpkernel.__file__, hpkernel.isa(), multidouble.__file__)" 2>&1)
log "import: $IM"
case "$IM" in *site_A170*) ;; *) fin 2;; esac
git -C $LV fetch -q origin || exit 3
for f in resample_m.py:4de5c3174ad1bad3a5a311f909db9d3ecec64b5b patch_held2.py:ed6e5b84de0fc6b591771caa733a36787439af3e \
         kmax_rule.py:ea7e47764830fba3a851916e844ecb5511c89693 kstar_stage.sh:1c40378786bc9dceb2798e5bae1ba2f5c20e037e \
         hold_timeouts.sh:b9a711cad555836b1887162281073b955c42ce21 kstar_gain.py:e74b4fc7464175341dc0b9a77e60507eeccf4363 \
         kstar_summary.py:8e22d799c3822f57919018f60b63beb59bded157; do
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
export HP_EXACT_RECIP=1 HP_EXACT_DMAT=1 HP_HORIZON_RELAXED=1 OPENBLAS_NUM_THREADS=1
cd $HP || fin 1
S13=$L/rls13/release_ls_h13_D${DF}_step.npz
R13=$R3/release_ls_h13_D$DF.npz
if [ ! -s $R13 ]; then
  [ -s $S13 ] || fin 4
  log "h13 from v1's outer-0 state $(basename $S13) (blob $(git -C $LV hash-object --no-filters $S13 | cut -c1-8)), Newton-Krylov, into rls13a"
  PYTHONPATH=$SITE nice -n 10 timeout 80h $PY -u form_s.py release_ls $S13 $R3 --harm 13 --kmax 13 --jac qd --res od \
    --inner nk --target nk --tol 1e-48 --tol_h 1e-44 --ddelta 1e-25 --threads $TH --outer 8 --inner_chord 0 \
    --commit $COMMIT > $R3/rls.log 2>&1
  log "rls13a rc $? ($(grep -E '^  h13 outer' $R3/rls.log | tail -1 | cut -c1-160))"
fi
[ -s $R13 ] || fin 4
TS=$O/h13_M48_ph.npz
FIN=$O/release_ls_h23_D$DF.npz
if [ ! -s $FIN ]; then
  [ -s $O/h13_M48.npz ] || PYTHONPATH=$SITE:$HP $PY $T/resample_m.py $R13 $O/h13_M48.npz 48 > $O/resample.log 2>&1 || fin 5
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
