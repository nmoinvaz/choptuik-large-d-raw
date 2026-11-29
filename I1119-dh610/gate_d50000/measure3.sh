#!/bin/bash
# #1119: the queue trimmed at t5's request: after measure2.sh's d50k_prof run (D 50000 state, ks 27918, counters on) the new
# build at ks 27918 (timing, counters off) and the old build at ks 27918 (the comparison), then the new build at ks 51000.
# The D 20000 runs, ks 21000 and 40000 wait for Nathan's choice of step 2's option. One job at a time on 4 threads at nice 19,
# each starting at 35 GB available.
set -u
R=$HOME/Source/i1119-run
PY=$HOME/Source/venv-i1058/bin/python
S50=$HOME/Source/choptuik-large-d-raw-1088a-live/I1098-dh610/ladder/D50000/jump/start_kc260.npz
ST=$R/status5
log() { echo "$(date -u '+%F %T') $*" >> "$ST"; }
gate() { while [ "$(free -g | awk '/^Mem:/{print $7}')" -lt 35 ]; do sleep 60; done; }
: > "$ST"
# ks_resid.py imports form_s from its working directory
cd "$HOME/Source/choptuik-i1119/hp" || exit 1
# measure2.sh goes on after d50k_prof with ks 21000; stop it as that run starts (its ops conversion has finished by then)
until grep -q "d50k_prof ks 27918 exit [0-9]" "$R/status4"; do sleep 2; done
if ! grep -q "d50k_prof ks 27918 exit 0" "$R/status4"; then
  systemctl --user stop i1119-measure2.service
  log "d50k_prof failed; measure2 stopped; queue not started"
  exit 1
fi
until grep -q "d50k_new ks 21000 start" "$R/status4"; do sleep 1; done
systemctl --user stop i1119-measure2.service
log "measure2 stopped at its d50k_new ks 21000 start; its D 20000 and ks 21000, 40000 runs are dropped"
run() {
  local name=$1 site=$2 state=$3 ks=$4; shift 4
  gate
  log "$name ks $ks start"
  env "$@" HP_HORIZON_RELAXED=1 PYTHONPATH="$R/$site" nice -n 19 "$PY" "$R/ks_resid.py" "$state" "$ks" \
    --threads=4 --parts=8 --out="$R/res/$name" > "$R/res/$name.log" 2>&1
  log "$name ks $ks exit $?"
}
cmp_() { "$PY" "$R/compare.py" "$R/res/$1_ks$3.npz" "$R/res/$2_ks$3.npz" | tee -a "$R/res/compare.log" >> "$ST"; }
run d50k_new27918 site_pr "$S50" 27918
run d50k_old27918 site "$S50" 27918
cmp_ d50k_old27918 d50k_new27918 27918
cmp_ d50k_old27918 d50k_prof 27918
run d50k_new51000 site_pr "$S50" 51000
touch "$R/DONE5"
log done
