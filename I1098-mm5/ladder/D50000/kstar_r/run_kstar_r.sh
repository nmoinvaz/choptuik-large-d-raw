#!/bin/bash
# #1098, D 50000's k* stage rerun (mm5, 2026-12-04): far_point3.sh's step 5 with kstar_stage.sh v5 and kstar_summary.py
# v2, which take h15's Delta-floor record when h15 was not released (v4 stopped with rc 4: "no release record of h15").
# The re-converge's limit is v4's KSTAR_CAP (200 h by default), not hold_timeouts.sh: that script matches a timeout by
# the tail folder's path and quits at once on tail/run.log's "job rc 4" line (D 10000's v3 failure). The tail folder is
# read only. gain.log is the earlier k* run's (same final state, blob-checked below), which v4's stage reuses. Run
# detached; the last act is the "job rc" line of kstar_r/run.log.
#
#     run_kstar_r.sh          (HP, SITE: the tail's and the #1146 h19 fix's code and kernel, read only)
{
O=$HOME/Source/choptuik-large-d-raw/I1098-mm5/ladder/D50000; K=$O/kstar_r; T=$K/tools
export HP=$HOME/Source/choptuik-nk/hp SITE=$HOME/Source/site_A_d50k PY=$HOME/venv-314/bin/python COMMIT=16166226
H() { git hash-object --no-filters "$1"; }
for f in kstar_summary.py:061c586a9867fd4b1a3bd05dd31a4bfdaac27277 kstar_stage.sh:b5d1ae824a0e901722fda6ce081026f7bc863c1c \
         kstar_gain.py:e74b4fc7464175341dc0b9a77e60507eeccf4363; do
  [ "$(H $T/${f%%:*})" = "${f#*:}" ] || { echo "tools/${f%%:*}: blob differs"; exit 3; }
done
[ "$(H $K/gain.log)" = 1ebc55fc226876c0c28f9b3e61c2e4859c91de20 ] || { echo "gain.log: blob differs"; exit 3; }
[ "$(shasum -a 256 < $O/tail/release_ls_h23_D50000.0000.npz | cut -d' ' -f1)" = 24e9b8d137b85fc94257b538a61c518a79f310d6b2e3598ae48e82d3ffa67fdc ] \
  || { echo "tail's h23 state differs"; exit 4; }
[ "$(shasum -a 256 < $O/tail/release_ls_h15_D50000.0000.npz | cut -d' ' -f1)" = 6a7f3236f7ab1620b7e8367e70d084c580b7c4f36a49765c72d3c8db549cc9fa ] \
  || { echo "tail's h15 state differs"; exit 4; }
[ "$(git -C $HP rev-parse --short=8 HEAD)" = $COMMIT ] || { echo "HP is not at $COMMIT"; exit 5; }
EXTRA= INNER_CHORD=0 bash $T/kstar_stage.sh $O/tail $K 10
r=$?
echo "kstar rc $r $(date -u +%H:%M:%S)" >> $K/run.log
echo "job rc $r $(date -u +%H:%M:%S)" >> $K/run.log
exit $r
}
