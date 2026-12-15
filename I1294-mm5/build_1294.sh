#!/bin/bash
# build_1294.sh : t5's 22:29 order (m381): main 55e8acb2 into a new venv beside the running one. Touches no running job's venv or checkout.
S=$HOME/Source; W=$S/choptuik-i1294; V=$S/venv-1294; O=$S/raw-1274/I1294-mm5
source $HOME/.cargo/env
unset HP_FFT_DMAT
stamp() { echo "$(date -u '+%F %T') $1"; }
cd "$W" || exit 90
git -C "$W" rev-parse HEAD
stamp "venv start"
uv venv --seed --python 3.14 "$V" || exit 91
uv pip install --python "$V/bin/python" -r requirements.txt || exit 92
PIP_NO_CACHE_DIR=1 "$V/bin/python" -m pip uninstall -y multidouble
echo "pip uninstall rc $?"
stamp "venv end"
export VIRTUAL_ENV="$V" PATH="$V/bin:$PATH"
export CARGO_PROFILE_RELEASE_STRIP=false CARGO_BUILD_JOBS=4 CARGO_INCREMENTAL=0
python3 -I "$O/sample_1294.py" $$ "$O/mem_build.log" --interval 10 --kill_below 2.0 &
SAMP=$!
stamp "build start"
/usr/bin/time -l -o "$O/time_build.txt" nice -n 10 bash hp/build.sh > "$O/build.log" 2>&1
RC=$?
stamp "build end rc $RC"
echo "$RC" > "$O/build_rc.txt"
echo "build.sh rc $RC"
