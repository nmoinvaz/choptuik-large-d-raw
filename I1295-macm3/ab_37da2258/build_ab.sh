#!/bin/bash
# #1295 A/B on macm3: the hp kernel at 37da2258~1 (pre, c898bc3b) and at 37da2258 (post), each in its own venv.
# Same recipe for both (t5's m409): no fat LTO, 16 codegen units, no strip, nice 10, one build at a time.
# usage: build_ab.sh pre|post
set -uo pipefail
export PATH=$HOME/.cargo/bin:$PATH
K=$1
F=$HOME/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258
W=$HOME/Source/ab-$K
V=$HOME/Source/venv-ab-$K
L=$F/build_$K.log
sample() {
  local root=$1
  while kill -0 "$root" 2>/dev/null; do
    ps -axo pid=,ppid=,rss= | awk -v r="$root" -v t="$(date -u +%H:%M:%S)" '
      {p[$1]=$2; rss[$1]=$3; ids[NR]=$1}
      END{s[r]=1; ch=1; while(ch){ch=0; for(i in ids){id=ids[i]; if(!(id in s) && (p[id] in s)){s[id]=1; ch=1}}}
          tot=0; n=0; for(id in s){tot+=rss[id]; n++}; print t, tot, n}' >> "$F/build_${K}_rss.log"
    echo "$(date -u +%H:%M:%S) $(sysctl -n vm.loadavg)" >> "$F/build_${K}_load.log"
    sleep 15
  done
}
: > "$F/build_${K}_rss.log"
: > "$F/build_${K}_load.log"
cd $W
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, host $(hostname -s), $(git rev-parse HEAD)" > $L
echo "uv: $(command -v uv || echo absent)" >> $L
sample $$ &
SP=$!
echo "venv start $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $L
python3.14 -m venv $V >> $L 2>&1 || { echo "venv failed" >> $L; echo 1 > $F/build_$K.exit; kill $SP; exit 1; }
source $V/bin/activate
echo "python $(python -V) $(which python)" >> $L
caffeinate -is nice -n 10 python -m pip install -r requirements.txt >> $L 2>&1 || { echo "pip install failed" >> $L; echo 1 > $F/build_$K.exit; kill $SP; exit 1; }
PIP_NO_CACHE_DIR=1 python -m pip uninstall -y multidouble >> $L 2>&1
echo "venv end $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $L
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_PROFILE_RELEASE_STRIP=false
echo "build start $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $L
caffeinate -is /usr/bin/time -l nice -n 10 bash hp/build.sh >> $L 2>&1
rc=$?
echo "build end $(date -u '+%Y-%m-%d %H:%M:%S') UTC exit $rc" >> $L
echo $rc > $F/build_$K.exit
(cd $W/hp && python -I -c "import hpkernel, multidouble; print('hpkernel.__file__ =', hpkernel.__file__); print('multidouble.__file__ =', multidouble.__file__)") >> $L 2>&1
kill $SP 2>/dev/null
