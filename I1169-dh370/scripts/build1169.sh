#!/bin/bash
# hp release build of wip/i1169-md690 on dh370 into ~/Source/venv-1169, low-memory recipe (same bits as fat LTO, AGENTS.md #600 #604)
set -euo pipefail
WT=$HOME/Source/choptuik-1169md
OUT=$HOME/Source/choptuik-large-d-raw/I1169-dh370/scripts
[ -d $HOME/Source/venv-1169 ] || python3.14 -m venv $HOME/Source/venv-1169
export VIRTUAL_ENV=$HOME/Source/venv-1169
export PATH=$VIRTUAL_ENV/bin:$PATH
pip install -q -r $WT/requirements.txt
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_BUILD_JOBS=6
date -u '+%F %T build start'
( while true; do echo "$(date -u '+%F %T') $(free -m | awk '/Mem/{print "used_mb",$3,"avail_mb",$7}') $(ps -C rustc -o rss= | sort -n | tail -1) rustc_max_rss_kb"; sleep 30; done ) >> $OUT/mem_build1169.log &
MEMPID=$!
cd $WT/hp
/usr/bin/time -v nice -n 10 ./build.sh
kill $MEMPID || true
date -u '+%F %T build end'
python - <<'PY'
import hpkernel, multidouble
print(hpkernel.__file__, hpkernel.isa(), multidouble.isa())
PY
