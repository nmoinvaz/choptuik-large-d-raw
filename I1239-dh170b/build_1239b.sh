#!/bin/bash
# native release build of a8f02ad6 of wip/i1239-newton-loop-f64 (on 1c586889; multisolver 0.5.1) into a new venv, low-memory recipe, 6 jobs
W=/home/nathan/Source/choptuik-1239b; V=/home/nathan/Source/venv-1239b; L=/home/nathan/Source/build_1239b
cd $W || exit 1
echo "venv start $(date -u '+%F %T') UTC" > $L.log
~/.local/bin/uv venv --python 3.14 $V >> $L.log 2>&1 && VIRTUAL_ENV=$V ~/.local/bin/uv pip install -r requirements.txt >> $L.log 2>&1 || { echo "venv failed" >> $L.log; exit 2; }
export VIRTUAL_ENV=$V PATH=$V/bin:$PATH
echo "build start $(date -u '+%F %T') UTC" >> $L.log
CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=6 nice -n 10 /usr/bin/time -v bash hp/build.sh >> $L.log 2>&1
RC=$?
V=$V; echo "hpkernel $($V/bin/python -c 'import hpkernel;print(hpkernel.__file__)' 2>&1)" >> $L.log
echo "multidouble pkg $($V/bin/python -m pip show multidouble 2>&1 | head -3 | tr '\n' ' '); $(cat $V/lib/python3.14/site-packages/multidouble-*.dist-info/direct_url.json 2>/dev/null)" >> $L.log
echo "build end $(date -u '+%F %T') UTC rc $RC" >> $L.log
exit $RC
