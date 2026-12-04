#!/bin/bash
# #1157 on dh170: build origin/main's hp (low-memory recipe) and run the bit checks. Run inside the capped unit:
#   systemd-run --user --unit=i1157run --collect -p MemoryMax=26G -p MemorySwapMax=0 -p Nice=15 bash run1157.sh
# Writes into this folder: build.log, versions.txt, mem.log, bits_*.log, exit_codes.txt.
WT=/home/nathan/Source/choptuik-1157
OUT=$(cd "$(dirname "$0")" && pwd)
cd "$WT" || exit 9
export VIRTUAL_ENV=$WT/.venv PATH=$WT/.venv/bin:$PATH
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=6
CG=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)
now() { date -u '+%F %T'; }
{ echo "# $(now) UTC worktree $WT at $(git rev-parse HEAD), $(rustc --version), $(cargo --version), maturin $(maturin --version), python $(python --version 2>&1)"
  echo "# env: CARGO_PROFILE_RELEASE_LTO=$CARGO_PROFILE_RELEASE_LTO CARGO_PROFILE_RELEASE_CODEGEN_UNITS=$CARGO_PROFILE_RELEASE_CODEGEN_UNITS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS"
  echo "# cgroup $CG memory.max $(cat $CG/memory.max) memory.swap.max $(cat $CG/memory.swap.max)"; } > "$OUT/build.log"
# the unit's memory every 30 s (memory.peak is the cgroup's high-water mark, bytes), and the largest rustc RSS
( while :; do
    echo "$(now) current $(cat $CG/memory.current) peak $(cat $CG/memory.peak) avail_kB $(awk '/MemAvailable/{print $2}' /proc/meminfo) rustc_rss_kB $(ps -C rustc -o rss= | sort -n | tail -1)"
    sleep 30
  done ) >> "$OUT/mem.log" 2>&1 &
SAMP=$!
nice -n 15 /usr/bin/time -v bash hp/build.sh >> "$OUT/build.log" 2>&1
rc=$?
echo "# $(now) UTC build exit $rc; cgroup memory.peak $(cat $CG/memory.peak); oom events: $(grep -E '^(oom|oom_kill) ' $CG/memory.events | tr '\n' ' ')" >> "$OUT/build.log"
echo "build $rc" > "$OUT/exit_codes.txt"
echo "$(now) current $(cat $CG/memory.current) peak $(cat $CG/memory.peak) (build end)" >> "$OUT/mem.log"
{ echo "## git"; echo "HEAD $(git rev-parse HEAD)"; echo "hp tree $(git rev-parse HEAD:hp)"
  echo "kernel files differing from 740b026d: $(git diff 740b026d HEAD -- hp/src hp/Cargo.toml hp/Cargo.lock hp/pyproject.toml hp/python | wc -l) diff lines"
  echo "## hp/Cargo.lock"; grep -A1 -E '^name = "(multidouble|multishoot|multisolver)"' hp/Cargo.lock
  echo "## hpkernel"; python -c 'import hpkernel,multidouble; print(hpkernel.__file__); print("isa", hpkernel.isa(), multidouble.isa())'
  so=$(python -c 'import hpkernel,os; print(os.path.dirname(hpkernel.__file__))')/*.so
  echo "## crate strings in the .so"; strings -n 8 $so 2>/dev/null | grep -oE '(multidouble|multishoot|multisolver)[-/][0-9][^/ ]*' | sort -u | head -20
  echo "## python multidouble"; cat .venv/lib/python3.14/site-packages/multidouble-*.dist-info/direct_url.json; echo
  echo "## cpu"; grep -m1 'model name' /proc/cpuinfo; grep -o -w -E 'avx512f|avx2|fma' /proc/cpuinfo | sort -u | tr '\n' ' '; echo; } > "$OUT/versions.txt" 2>&1
if [ $rc -ne 0 ]; then kill $SAMP; echo "# $(now) UTC build failed; checks do not start" >> "$OUT/build.log"; exit $rc; fi
cd "$WT/hp" || exit 9
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
R=$OUT/refs
# the control for ref: one hash character changed in a copy of the reference
python3 - "$R/T81/ref_main.json" "$OUT/ref_main_tampered.json" > "$OUT/tamper_note.txt" <<'PY'
import json, sys
d = json.load(open(sys.argv[1]))
k = sorted(d["48"])[0]
v = d["48"][k]
d["48"][k] = v[:-1] + ("0" if v[-1] != "0" else "1")
json.dump(d, open(sys.argv[2], "w"), indent=1)
print(f"M 48 {k}: last character of {v[:16]}... changed")
PY
(
  nice -n 10 python highm_check.py ref --compare=$R/T81/ref_main.json --Ms=48,64,80 > "$OUT/bits_ref.log" 2>&1; echo "ref_T81 $?" >> "$OUT/exit_codes.txt"
  nice -n 10 python highm_check.py ref --compare=$OUT/ref_main_tampered.json --Ms=48 > "$OUT/bits_ref_control.log" 2>&1; echo "ref_control_tampered $?" >> "$OUT/exit_codes.txt"
  nice -n 10 python highm_check.py ref --compare=$R/T45-win/ref_new.json --Ms=48,64,80 > "$OUT/bits_ref_T45win.log" 2>&1; echo "ref_T45win $?" >> "$OUT/exit_codes.txt"
) &
P1=$!
(
  nice -n 10 python highm_check.py jets --compare=$R/anm-mac/jets_inputs/jets_inputs.json > "$OUT/bits_jets.log" 2>&1; echo "jets $?" >> "$OUT/exit_codes.txt"
  nice -n 10 python highm_check.py jets --compare=$R/anm-mac/jets_inputs/jets_inputs.json --mutate=kappa > "$OUT/bits_jets_control.log" 2>&1; echo "jets_mutate_kappa $?" >> "$OUT/exit_codes.txt"
) &
P2=$!
(
  nice -n 10 python highm_check.py scaled --compare=$R/T81/scaled_main.json > "$OUT/bits_scaled.log" 2>&1; echo "scaled $?" >> "$OUT/exit_codes.txt"
) &
P3=$!
wait $P1 $P2 $P3
echo "# $(now) UTC checks done; cgroup memory.peak $(cat $CG/memory.peak)" >> "$OUT/mem.log"
kill $SAMP
echo "$(now)" > "$OUT/checks.done"
