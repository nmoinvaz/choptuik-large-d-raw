#!/bin/bash
# stage 0: native release build of origin/main 25ad750de into venv-1326s5, low-memory recipe, 3 jobs, nice 15
W=/home/nathan/Source/choptuik-1326s5; V=/home/nathan/Source/venv-1326s5; O=/home/nathan/Source/out-1326s5; L=$O/build.log
cd $W || exit 1
echo "venv start $(date -u '+%F %T') UTC" > $L
~/.local/bin/uv venv --python 3.14 $V >> $L 2>&1 && VIRTUAL_ENV=$V ~/.local/bin/uv pip install -r requirements.txt >> $L 2>&1 || { echo "venv failed" >> $L; exit 2; }
export VIRTUAL_ENV=$V PATH=$V/bin:$PATH CARGO_TARGET_DIR=$O/target
echo "build start $(date -u '+%F %T') UTC" >> $L
CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=3 nice -n 15 /usr/bin/time -v bash hp/build.sh >> $L 2>&1
RC=$?
echo "build end $(date -u '+%F %T') UTC rc $RC" >> $L
exit $RC
