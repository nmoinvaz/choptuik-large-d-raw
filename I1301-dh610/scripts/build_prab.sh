#!/bin/bash
# build_prab.sh ARM... : build each named arm of #1301 on dh610 (prep_prab.sh made its worktree) into its own venv,
# one after another: fat release build (hp/build.sh, target-cpu=native), 6 jobs on CPUs 0-7 at nice 19, beside the
# B384 unit on CPUs 10-19.
S=$HOME/Source; O=$S/raw-1301/I1301-dh610/build
source "$HOME/.cargo/env"
unset HP_FFT_DMAT HP_COLS_FORM
stamp() { date -u '+%F %T'; }
for A in "$@"; do
  W=$S/prab-$A; V=$S/venv-prab-$A; L=$O/$A
  echo "$(stamp) $A: start" | tee -a "$O/builds.log"
  { uv venv --seed --python 3.14 "$V" && uv pip install --python "$V/bin/python" -r "$W/requirements.txt"; } > "$L/venv.log" 2>&1 \
    || { echo "$(stamp) $A: venv failed" | tee -a "$O/builds.log"; continue; }
  "$V/bin/python" -m pip uninstall -y multidouble >> "$L/venv.log" 2>&1
  rustc --version > "$L/rustc.txt"
  ( cd "$W" && export VIRTUAL_ENV="$V" PATH="$V/bin:$PATH" CARGO_BUILD_JOBS=6 CARGO_INCREMENTAL=0 && \
      /usr/bin/time -v -o "$L/time_build.txt" taskset -c 0-7 nice -n 19 bash hp/build.sh > "$L/build.log" 2>&1 )
  rc=$?
  echo "$rc" > "$L/build_rc.txt"
  ( cd "$W/hp" && "$V/bin/python" -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" ) > "$L/import.txt" 2>&1
  echo "$(stamp) $A: build rc $rc; $(tail -1 "$L/build.log"); $(head -1 "$L/import.txt")" | tee -a "$O/builds.log"
done
