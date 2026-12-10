#!/bin/bash
# native release build of origin/main 435c8639 (multidouble 6.10.0, multisolver 0.3.3, multishoot 5.3.2) into a new venv, low-memory recipe, 6 jobs
W=/home/nathan/Source/choptuik-main-1210; V=/home/nathan/Source/venv-main-1210; L=/home/nathan/Source/build_main_1210
cd $W || exit 1
echo "venv start $(date -u '+%F %T') UTC" > $L.log
~/.local/bin/uv venv --python 3.14 $V >> $L.log 2>&1 && VIRTUAL_ENV=$V ~/.local/bin/uv pip install -r requirements.txt >> $L.log 2>&1 || { echo "venv failed" >> $L.log; exit 2; }
export VIRTUAL_ENV=$V PATH=$V/bin:$PATH
echo "build start $(date -u '+%F %T') UTC" >> $L.log
CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=6 nice -n 10 /usr/bin/time -v bash hp/build.sh >> $L.log 2>&1
RC=$?
echo "build end $(date -u '+%F %T') UTC rc $RC" >> $L.log
exit $RC
