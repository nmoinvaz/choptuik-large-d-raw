#!/bin/bash
# build_1300.sh ARM... : build each named arm of #1300 (run_1300.sh checked out its worktree), as #1301 did, into its own venv, one after
# another: fat release build (hp/build.sh), rustc as installed, CARGO_PROFILE_RELEASE_STRIP=false (macOS 27), 4 jobs,
# nice 10, the I1295-mm5 recipe. Free memory is logged every 30 s, alert only.
S=$HOME/Source; O=$S/raw-1300/I1300-mm5/e2e/build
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
  ( cd "$W" && export VIRTUAL_ENV="$V" PATH="$V/bin:$PATH" CARGO_PROFILE_RELEASE_STRIP=false CARGO_BUILD_JOBS=4 \
      CARGO_INCREMENTAL=0 && /usr/bin/time -l -o "$L/time_build.txt" nice -n 10 bash hp/build.sh > "$L/build.log" 2>&1 )
  rc=$?
  echo "$rc" > "$L/build_rc.txt"
  ( cd "$W/hp" && "$V/bin/python" -c "import hpkernel; print(hpkernel.__file__, hpkernel.isa())" ) > "$L/import.txt" 2>&1
  echo "$(stamp) $A: build rc $rc; $(tail -1 "$L/build.log"); $(head -1 "$L/import.txt")" | tee -a "$O/builds.log"
done
