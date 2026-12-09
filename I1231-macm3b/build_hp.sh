#!/bin/bash
# #1231: native hp build on macm3, low-memory recipe (24 GB machine), wall time and largest-process RSS by /usr/bin/time -l.
set -uo pipefail
O=$HOME/Source/choptuik-large-d-raw-i1153/I1231-macm3b
export PATH=$HOME/.cargo/bin:$PATH
source $HOME/Source/venv-macm3-i1231b/bin/activate
cd $HOME/Source/choptuik-i1231m3b
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC build start, $(git rev-parse --short=9 HEAD)" > $O/build.log
CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 /usr/bin/time -l caffeinate -is nice -n 10 bash hp/build.sh >> $O/build.log 2>&1
echo "$(date -u '+%Y-%m-%d %H:%M:%S') UTC build end, rc $?" >> $O/build.log
