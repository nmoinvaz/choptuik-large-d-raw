#!/bin/bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
V=/Users/nathan/Source/venv-1328s4
W=/Users/nathan/Source/choptuik-1328s4
O=/Users/nathan/Source/out-1328s4
/opt/homebrew/bin/python3.14 -m venv "$V"
"$V/bin/python" -m pip install -q --no-cache-dir -r "$W/requirements.txt"
cd "$W"
date -u '+build start %Y-%m-%d %H:%M:%S'
PATH="$V/bin:$PATH" VIRTUAL_ENV="$V" CARGO_TARGET_DIR="$O/target" CARGO_BUILD_JOBS=3 CARGO_PROFILE_RELEASE_LTO=false \
  CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 bash hp/build.sh
date -u '+build end %Y-%m-%d %H:%M:%S'
du -sh "$O/target"
