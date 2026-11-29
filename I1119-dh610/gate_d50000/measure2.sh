#!/bin/bash
# #1119: the runs of measure.sh after its build (BUILT_PR), in the order the gate needs: the D 6666 tile count and bits
# first, then the profile run of the D 50000 state at ks 27918 with the operand dump for #1120, then the timings. One job at
# a time on 4 threads at nice 19, each starting at 35 GB available (ks_resid.py reads only --key=value flags).
set -u
R=$HOME/Source/i1119-run
PY=$HOME/Source/venv-i1058/bin/python
LAD=$HOME/Source/choptuik-large-d-raw-1088a-live/I1098-dh610/ladder
S50=$LAD/D50000/jump/start_kc260.npz
S20=$LAD/kstime/L20000.npz
S66=$LAD/D6666/jump/jump_ks7300.npz
ST=$R/status4
log() { echo "$(date -u '+%F %T') $*" >> "$ST"; }
gate() { while [ "$(free -g | awk '/^Mem:/{print $7}')" -lt 35 ]; do sleep 60; done; }
: > "$ST"
# ks_resid.py imports form_s from its working directory
cd "$HOME/Source/choptuik-i1119/hp" || exit 1
until [ -f "$R/BUILT_PR" ]; do sleep 2; done
# measure.sh would start its own runs (a different order) after the build
systemctl --user stop i1119-measure.service
log "built; measure.sh stopped"
# run NAME SITE STATE KS [ENV=VALUE ...]
run() {
  local name=$1 site=$2 state=$3 ks=$4; shift 4
  gate
  log "$name ks $ks start"
  env "$@" HP_HORIZON_RELAXED=1 PYTHONPATH="$R/$site" nice -n 19 "$PY" "$R/ks_resid.py" "$state" "$ks" \
    --threads=4 --parts=8 --out="$R/res/$name" > "$R/res/$name.log" 2>&1
  log "$name ks $ks exit $?"
}
cmp_() { "$PY" "$R/compare.py" "$R/res/$1_ks$3.npz" "$R/res/$2_ks$3.npz" | tee -a "$R/res/compare.log" >> "$ST"; }
# D 6666 at ks 8600 (the ladder's range): no pair past 2^13, so no tile; the bits must not change
run d6666_new site_pr "$S66" 8600 MD_SERIES_PROFILE=1
run d6666_old site "$S66" 8600
cmp_ d6666_old d6666_new 8600
# D 50000 state at ks 27918: the profile counters and the first two pairs past 2^13 dumped for #1120
mkdir -p "$R/ops_ks27918"
run d50k_prof site_pr "$S50" 27918 MD_SERIES_PROFILE=1 MD_SERIES_OPS="$R/ops_ks27918"
"$PY" -I "$R/ops_to_npz.py" "$R"/ops_ks27918/pair0.bin "$R"/ops_ks27918/pair1.bin >> "$ST" 2>&1
# timings with the counters off
for ks in 21000 27918 40000 51000; do run d50k_new site_pr "$S50" $ks; done
# D 20000 state
for ks in 27918 51000 80000; do run d20k_new site_pr "$S20" $ks; done
# the old build's residuals at the ks it can do, for the comparison
run d50k_old site "$S50" 21000
cmp_ d50k_old d50k_new 21000
run d50k_old site "$S50" 27918
cmp_ d50k_old d50k_new 27918
touch "$R/DONE4"
log done
