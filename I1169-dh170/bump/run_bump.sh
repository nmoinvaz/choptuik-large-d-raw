#!/bin/bash
# #1169 bump on dh170: hp's pins at multidouble 6.8.0 (branch bump/multidouble-6.8). Builds hp (low-memory recipe) in a venv of
# its own, then runs the x86 Linux bit checks against the stored references. Run inside the capped unit:
#   systemd-run --user --unit=i1169bump --collect -p MemoryMax=26G -p MemorySwapMax=0 -p Nice=15 bash run_bump.sh
# Writes into this folder: build.log, versions.txt, mem.log, bits_*.log, check_*.log, det_*.log, exit_codes.txt.
WT=/home/nathan/Source/choptuik-1169-bump
VENV=/home/nathan/Source/choptuik-1169-bump-venv
OUT=$(cd "$(dirname "$0")" && pwd)
RAW=$(cd "$OUT/../.." && pwd)
cd "$WT" || exit 9
export VIRTUAL_ENV=$VENV PATH=$VENV/bin:$PATH
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=6
CG=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)
now() { date -u '+%F %T'; }
{ echo "# $(now) UTC worktree $WT at $(git rev-parse HEAD), $(rustc --version), $(cargo --version), maturin $(maturin --version), python $(python --version 2>&1)"
  echo "# env: CARGO_PROFILE_RELEASE_LTO=$CARGO_PROFILE_RELEASE_LTO CARGO_PROFILE_RELEASE_CODEGEN_UNITS=$CARGO_PROFILE_RELEASE_CODEGEN_UNITS CARGO_BUILD_JOBS=$CARGO_BUILD_JOBS"
  echo "# cgroup $CG memory.max $(cat $CG/memory.max) memory.swap.max $(cat $CG/memory.swap.max)"
  # the package keeps its version number across commits, so an older install would be kept: none may be there
  echo "# before the build: $(python -m pip list 2>/dev/null | grep -i -E 'multidouble|hpkernel' | tr '\n' ' ')"
  python -m pip uninstall -y multidouble hpkernel 2>&1 | tail -n 2
  echo "# after the uninstall: $(python -m pip list 2>/dev/null | grep -i -E 'multidouble|hpkernel' | tr '\n' ' ')"; } > "$OUT/build.log" 2>&1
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
{ echo "## git"; echo "HEAD $(git rev-parse HEAD)"; echo "base $(git rev-parse origin/main) (merge-base $(git merge-base origin/main HEAD))"
  echo "kernel files differing from f3ef2182 (the hpkernel of the 1157 venv): $(git diff f3ef2182 HEAD -- hp/src hp/python | wc -l) diff lines in hp/src and hp/python"
  git diff --stat f3ef2182 HEAD -- hp/Cargo.toml hp/Cargo.lock hp/pyproject.toml hp/modecount_cx/Cargo.toml hp/modecount_cx/Cargo.lock requirements-dd.txt | cat
  echo "## hp/Cargo.lock"; grep -A1 -E '^name = "(multidouble|multishoot|multisolver)"' hp/Cargo.lock
  echo "## hpkernel"; python -c 'import hpkernel,multidouble; print(hpkernel.__file__); print("isa", hpkernel.isa(), multidouble.isa()); print(multidouble.__file__)'
  so=$(python -c 'import hpkernel,os; print(os.path.dirname(hpkernel.__file__))')/*.so
  echo "## crate strings in the .so"; strings -n 8 $so 2>/dev/null | grep -oE '(multidouble|multishoot|multisolver)[-/][0-9][^/ ]*' | sort -u | head -20
  echo "## python multidouble"; cat $VENV/lib/python3.14/site-packages/multidouble-*.dist-info/direct_url.json; echo
  echo "## cpu"; grep -m1 'model name' /proc/cpuinfo; grep -o -w -E 'avx512f|avx2|fma' /proc/cpuinfo | sort -u | tr '\n' ' '; echo; } > "$OUT/versions.txt" 2>&1
if [ $rc -ne 0 ]; then kill $SAMP; echo "# $(now) UTC build failed; checks do not start" >> "$OUT/build.log"; exit $rc; fi
cd "$WT/hp" || exit 9
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
R=$OUT/refs
# controls: one hash character changed in a copy of the reference
python3 - "$R/T81/ref_main.json" "$R/T81/scaled_main.json" "$OUT" > "$OUT/tamper_note.txt" <<'PY'
import json, sys
out = sys.argv[3]
d = json.load(open(sys.argv[1]))
k = sorted(d["48"])[0]
v = d["48"][k]
d["48"][k] = v[:-1] + ("0" if v[-1] != "0" else "1")
json.dump(d, open(f"{out}/ref_main_tampered.json", "w"), indent=1)
print(f"ref M 48 {k}: last character of {v[:16]}... changed")
s = json.load(open(sys.argv[2]))
def first_hash(o, path=()):
    if isinstance(o, dict):
        for kk in sorted(o):
            r = first_hash(o[kk], path + (kk,))
            if r: return r
    elif isinstance(o, str) and len(o) == 64 and all(c in "0123456789abcdef" for c in o):
        return path
path = first_hash(s)
o = s
for kk in path[:-1]: o = o[kk]
v = o[path[-1]]
o[path[-1]] = v[:-1] + ("0" if v[-1] != "0" else "1")
json.dump(s, open(f"{out}/scaled_main_tampered.json", "w"), indent=1)
print(f"scaled {'/'.join(path)}: last character of {v[:16]}... changed")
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
  nice -n 10 python highm_check.py scaled --compare=$OUT/scaled_main_tampered.json > "$OUT/bits_scaled_control.log" 2>&1; echo "scaled_control_tampered $?" >> "$OUT/exit_codes.txt"
) &
P3=$!
(
  # modecount_cx at multidouble 6.8.0 (hp/modecount_cx/Cargo.lock), then check 5 and the two det points of the Mac run
  (cd modecount_cx && cargo fetch --locked) > "$OUT/cx_build.log" 2>&1
  nice -n 10 bash modecount_build.sh >> "$OUT/cx_build.log" 2>&1; echo "cx_build $?" >> "$OUT/exit_codes.txt"
  nice -n 10 python -I modecount_check.py "$RAW/I609-macm3/states/modecount_state_D30.0688_M64.npz" --M=64 --threads=1 --quick \
    --regress="$RAW/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl" --regress_n=4 --out="$OUT/check_bump.jsonl" > "$OUT/check_bump.log" 2>&1
  echo "modecount_check_quick $?" >> "$OUT/exit_codes.txt"
  nice -n 10 python -I "$OUT/../clu_item3/sample_det.py" "$WT/hp" "$RAW/I609-macm3/states/modecount_state_D30.0688_M64.npz" \
    "$RAW/I473-macm3/data/modecount_D30.0688_M64_evals.jsonl" "$OUT/det_bump.json" --M=64 \
    --points=1.0877727272727267,4.79811235253509:4.047931818181818,4.79811235253509 --matrix > "$OUT/det_bump.log" 2>&1
  echo "sample_det $?" >> "$OUT/exit_codes.txt"
) &
P4=$!
wait $P1 $P2 $P3 $P4
echo "# $(now) UTC checks done; cgroup memory.peak $(cat $CG/memory.peak)" >> "$OUT/mem.log"
kill $SAMP
echo "$(now)" > "$OUT/checks.done"
