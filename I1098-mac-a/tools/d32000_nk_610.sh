#!/bin/bash
# #1098 (coordinator, 2026-11-30): D 32000 on dh610 from h13 on, by far_point3.sh (Newton-Krylov releases) over
# #1122's kernel A, in place of far_point2.sh's qd-Jacobian h13 and tail. It switches at the stage boundary: h5-h11 were
# released at 02:40 UTC (rls/release_ls_h11_D32000.0000.npz), and far_point3.sh keeps every stage whose final state
# exists, so it goes on from h13. Steps: stop the far_point2.sh unit (i1098-d32000c); make the NK checkout (16166226,
# with 3b3bfc60's ks_gate.py, blob a91c7363) and build hp f91c9c1e (d40a9c62's Rust over multidouble test/inline-relax
# A) into site_A610; then far_point3.sh (raw 10c1ed8d4) on the same OUT, start and gate.
#     d32000_nk_610.sh      (detached: systemd-run --user)
{
W=/home/nathan/Source/choptuik-large-d-1088a; G=/home/nathan/Source/choptuik-large-d
LV=/home/nathan/Source/choptuik-large-d-raw-1088a-live; O=$LV/I1098-dh610/ladder/D32000
NK=/home/nathan/Source/choptuik-nk; WA=/home/nathan/Source/i1098-hpA610; SITE=/home/nathan/Source/site_A610
PY=$(cat $W/python_path); TC=10c1ed8d4
log() { echo "$* $(date -u +%H:%M:%S)" >> $O/d32000.log; }
log "switch to far_point3.sh (NK) over kernel A from h13 on"
systemctl --user stop i1098-d32000c
log "far_point2.sh's unit i1098-d32000c stopped: $(systemctl --user is-active i1098-d32000c)"
[ -s $O/rls/release_ls_h11_D32000.0000.npz ] || { log "no h11 release: stop"; exit 2; }
git -C $G fetch -q origin wip/i1117-nk-fastmul7 wip/i1122-inline || exit 3
[ -d $NK ] || git -c core.autocrlf=false -C $G worktree add -q --detach $NK 16166226 || exit 3
git -C $G show 3b3bfc60:hp/ks_gate.py > $NK/hp/ks_gate.py
[ "$(git -C $LV hash-object --no-filters $NK/hp/ks_gate.py)" = a91c7363c93ccb2355ea5b72a29f0f9c600cf4b7 ] || { log "ks_gate.py blob differs"; exit 3; }
if [ ! -s $SITE/hpkernel/__init__.py ]; then
  [ -d $WA ] || git -C $G worktree add -q --detach $WA f91c9c1e || exit 3
  ( cd $WA/hp && CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=4 \
      RUSTFLAGS="-C target-cpu=native" /usr/bin/time -v nice -n 10 $PY -m maturin build --release -i $PY --out $WA/dist ) \
      > $O/buildA.log 2>&1 || { log "build failed"; exit 4; }
  $PY -m pip install --no-deps --target $SITE $WA/dist/hpkernel-*.whl > $O/installA.log 2>&1 || { log "install failed"; exit 4; }
  log "built hp f91c9c1e: $(grep -E 'Elapsed|Maximum resident' $O/buildA.log | tr -s ' ' | tr '\n' ';')"
fi
IM=$(cd /tmp && PYTHONPATH=$SITE $PY -c "import hpkernel; from multidouble import od_add_dd, od_axpy; print(hpkernel.__file__, hpkernel.isa())" 2>&1)
log "import: $IM"
case "$IM" in *site_A610*) ;; *) exit 4;; esac
git -C $LV fetch -q origin || exit 3
git -C $LV show $TC:I1098-mac-a/tools/far_point3.sh > $O/far_point3.sh
log "far_point3.sh (blob $(git -C $LV hash-object --no-filters $O/far_point3.sh)) on the same OUT"
TC=$TC W=$W LV=$LV HP=$NK/hp SITE=$SITE PY=$PY COMMIT=16166226 THREADS=10 \
  bash $O/far_point3.sh 32000 I1098-dh610/ladder/D32000/guess/guess_D32000.0000.npz fb5bf9b489c8412cbe6d34ec84333f65b9283d89 33000 $O
r=$?
log "far_point3 rc $r"
exit $r
}
