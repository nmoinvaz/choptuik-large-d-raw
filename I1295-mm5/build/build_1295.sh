#!/bin/bash
# build_1295.sh : t5's m388 (2026-12-16 00:42 UTC): PR #1295 at d1d5147d9 into a new venv beside the running ones, as build_1294.sh.
# Touches no running job's venv or checkout. Fat build when 18 GB or more is available, else the low-memory recipe.
S=$HOME/Source; W=$S/choptuik-i1295; V=$S/venv-1295; O=$S/raw-1274/I1295-mm5/build
source $HOME/.cargo/env
unset HP_FFT_DMAT
stamp() { echo "$(date -u '+%F %T') $1"; }
availgb() { vm_stat | awk -v ps="$(sysctl -n hw.pagesize)" '/Pages free/{f=$3} /Pages inactive/{i=$3} /Pages speculative/{s=$3} END{printf "%.1f", (f+i+s)*ps/1e9}'; }
cd "$W" || exit 90
git -C "$W" rev-parse HEAD
AV=$(availgb); echo "available before: $AV GB"
if awk -v a="$AV" 'BEGIN{exit !(a+0 >= 18)}'; then RECIPE="fat"; else RECIPE="lowmem"; export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16; fi
echo "recipe $RECIPE" | tee "$O/recipe.txt"
stamp "venv start"
uv venv --seed --python 3.14 "$V" || exit 91
uv pip install --python "$V/bin/python" -r requirements.txt || exit 92
PIP_NO_CACHE_DIR=1 "$V/bin/python" -m pip uninstall -y multidouble
echo "pip uninstall rc $?"
stamp "venv end"
export VIRTUAL_ENV="$V" PATH="$V/bin:$PATH"
export CARGO_PROFILE_RELEASE_STRIP=false CARGO_BUILD_JOBS=4 CARGO_INCREMENTAL=0
python3 -I "$O/sample_1295.py" $$ "$O/mem_build.log" --interval 10 --kill_below 2.0 &
stamp "build start"
/usr/bin/time -l -o "$O/time_build.txt" nice -n 10 bash hp/build.sh > "$O/build.log" 2>&1
RC=$?
stamp "build end rc $RC"
echo "$RC" > "$O/build_rc.txt"
echo "build.sh rc $RC"
