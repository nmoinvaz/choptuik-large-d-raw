#!/bin/bash
# native release build of 261e7da9 of wip/multi-crates-md7 (multidouble 7.2.0, multisolver 0.5.0, multishoot 7.0.0) into a new venv, low-memory recipe, 6 jobs
W=/home/nathan/Source/choptuik-md720; V=/home/nathan/Source/venv-md720; L=/home/nathan/Source/build_md720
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
