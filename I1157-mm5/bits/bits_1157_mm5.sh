#!/bin/bash
# #1157 on mm5 (2026-12-04): main 8fd4c93b (hp/ identical to 740b026d: multishoot 5.3.2, multidouble 6.4.0, multisolver
# 0.3.1) native release build with hp/build.sh (fat LTO, about 24 GB), then AGENTS.md's bit checks against the stored
# references (raw T81/ref_main.json, T81/scaled_main.json, anm-mac/jets_inputs/jets_inputs.json, blob-checked below):
# ref at M 48/64/80, scaled, jets, and the control jets --mutate=kappa, which must fail. The build waits until the
# k* re-converge has ended and the machine has memory for it; a watchdog kills the build, never the
# other jobs, if memory runs out. Detached; the last line of exits.txt is "done".
#
#     bits_1157_mm5.sh
{
set -u
export PATH=$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
O=$HOME/Source/choptuik-large-d-raw/I1157-mm5/bits; R=$HOME/Source/i1157-bits/refs
W=$HOME/Source/choptuik-i1157; V=$HOME/venv-i1157; PY=$V/bin/python
GATE_GB=33; KILL_GB=1.5; GATE_CAP_H=72
K=$HOME/Source/choptuik-large-d-raw/I1098-mm5/ladder/D50000/kstar_r
t() { date -u '+%F %T'; }
avail() {  # free + inactive + speculative, in GB
  vm_stat | awk '/page size of/ {ps=$8} /Pages free/ {f=$3} /Pages inactive/ {i=$3} /Pages speculative/ {s=$3} END {printf "%.1f", (f+i+s)*ps/2^30}'
}
echo "start $(t) (gate v2: also waits for the k* re-converge to end)" > $O/exits.txt
H() { git hash-object --no-filters "$1"; }
for f in ref_main.json:7fa3eba95cc3e7c91920f1766e043fffdac7f94c scaled_main.json:ba9d3f408b83facc918fbbaf6d6c5a0186d68487 \
         jets_inputs.json:0807f73d786b5e6f82c586799644ce2168cd6129; do
  [ "$(H $R/${f%%:*})" = "${f#*:}" ] || { echo "refs/${f%%:*}: blob differs $(t)" >> $O/exits.txt; exit 3; }
done
[ "$(git -C $W rev-parse --short=8 HEAD)" = 8fd4c93b ] || { echo "worktree is not at 8fd4c93b $(t)" >> $O/exits.txt; exit 4; }
echo "commit 8fd4c93b, refs blob-checked $(t)" >> $O/exits.txt

# gate: three samples in a row (60 s apart) with GATE_GB free or reclaimable
ok=0; n=0
while [ $ok -lt 3 ]; do
  a=$(avail)
  # the re-converge peaks at 28.8 GB (its NK products), so the build never runs beside it
  if grep -q "^job rc" $K/run.log && awk "BEGIN {exit !($a >= $GATE_GB)}"; then ok=$((ok+1)); else ok=0; fi
  n=$((n+1)); [ $((n % 10)) = 1 ] && echo "gate $(t): $a GB free+inactive (need $GATE_GB)" >> $O/gate.log
  [ $n -gt $((GATE_CAP_H * 60)) ] && { echo "gate: never reached $GATE_GB GB in $GATE_CAP_H h, exit 7 $(t)" >> $O/exits.txt; exit 7; }
  [ $ok -lt 3 ] && sleep 60
done
echo "gate open $(t): $(avail) GB" >> $O/exits.txt

# build, with the watchdog
cd $W/hp || exit 2
export VIRTUAL_ENV=$V PATH=$V/bin:$PATH CARGO_BUILD_JOBS=4 CARGO_INCREMENTAL=0 CARGO_PROFILE_RELEASE_STRIP=false
( while true; do
    a=$(avail)
    if awk "BEGIN {exit !($a < $KILL_GB)}"; then
      echo "watchdog $(t): $a GB left, killing the build" >> $O/exits.txt
      pkill -f "$W/"; exit 0
    fi
    sleep 3
  done ) &
WD=$!
echo "build start $(t)" >> $O/exits.txt
/usr/bin/time -l nice -n 10 bash build.sh > $O/build.log 2>&1
rc=$?
kill $WD 2>/dev/null
echo "build exit $rc $(t)" >> $O/exits.txt
grep -E "maximum resident set size|peak memory footprint|real" $O/build.log | tail -3 >> $O/exits.txt
[ $rc = 0 ] || { echo "done (build failed) $(t)" >> $O/exits.txt; exit $rc; }
$PY -c "import hpkernel, multidouble; print(hpkernel.__file__, hpkernel.isa(), multidouble.__file__, multidouble.isa())" > $O/site.txt 2>&1
echo "site: $(cat $O/site.txt)" >> $O/exits.txt
$PY -m pip list 2>/dev/null | grep -iE "hpkernel|multidouble|numpy|scipy|maturin" > $O/pip_list.txt
rustc --version > $O/rustc.txt 2>&1

export RAYON_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
run() { name=$1; shift; echo "start $name $(t)" >> $O/exits.txt; nice -n 10 "$@" > "$O/$name.log" 2>&1; echo "$name exit $? $(t)" >> $O/exits.txt; }
run highm_ref $PY -X utf8 highm_check.py ref --compare=$R/ref_main.json --Ms=48,64,80 --threads=4
run highm_scaled $PY -X utf8 highm_check.py scaled --compare=$R/scaled_main.json
run highm_jets $PY -X utf8 highm_check.py jets --compare=$R/jets_inputs.json
run highm_jets_kappa $PY -X utf8 highm_check.py jets --compare=$R/jets_inputs.json --mutate=kappa
echo "done $(t)" >> $O/exits.txt
exit 0
}
