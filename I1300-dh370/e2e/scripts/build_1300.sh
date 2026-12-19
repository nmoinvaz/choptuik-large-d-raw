#!/bin/bash
# build_1300.sh ARM... : build each named arm of #1300 on dh370 (i7-8700) (run_1300.sh checked out its worktree), as #1301 did, into its own venv,
# one after another: fat release build (hp/build.sh, target-cpu=native), 8 jobs on CPUs 0-11 at nice 19 (no other job of ours runs there; the
# desktop session and a Chrome tab add about 1.4 load). Venvs by python3.14 -m venv, as dh370's others (no uv here).
S=$HOME/Source; O=$S/raw-1300/I1300-dh370/e2e/build
source "$HOME/.cargo/env"; export PATH="$HOME/.local/bin:$PATH"
unset HP_FFT_DMAT HP_COLS_FORM
stamp() { date -u '+%F %T'; }
for A in "$@"; do
  W=$S/prab-$A; V=$S/venv-prab-$A; L=$O/$A
  echo "$(stamp) $A: start" | tee -a "$O/builds.log"
  { python3.14 -m venv "$V" && "$V/bin/python" -m pip install -q -r "$W/requirements.txt"; } > "$L/venv.log" 2>&1 \
    || { echo "$(stamp) $A: venv failed" | tee -a "$O/builds.log"; continue; }
  "$V/bin/python" -m pip uninstall -y multidouble >> "$L/venv.log" 2>&1
  rustc --version > "$L/rustc.txt"
  ( cd "$W" && export VIRTUAL_ENV="$V" PATH="$V/bin:$PATH" CARGO_BUILD_JOBS=8 CARGO_INCREMENTAL=0 && \
      /usr/bin/time -v -o "$L/time_build.txt" taskset -c 0-11 nice -n 19 bash hp/build.sh > "$L/build.log" 2>&1 )
  rc=$?
  echo "$rc" > "$L/build_rc.txt"
  ( cd "$W/hp" && "$V/bin/python" -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" ) > "$L/import.txt" 2>&1
  echo "$(stamp) $A: build rc $rc; $(tail -1 "$L/build.log"); $(head -1 "$L/import.txt")" | tee -a "$O/builds.log"
done
