#!/bin/bash
# #1294 on macm3: venv and hp build of main 55e8acb2 (multidouble 10.3.0, multishoot 10.1.1, multisolver 0.9.1).
# Low-memory recipe (no fat LTO, 16 codegen units), nice 10, tree RSS and load sampled every 15 s.
set -uo pipefail
export PATH=$HOME/.cargo/bin:$PATH
F=$HOME/Source/choptuik-large-d-raw/I1294-macm3
W=$HOME/Source/choptuik-1294
V=$HOME/Source/venv-1294
L=$F/build.log
sample() {
  local root=$1
  while kill -0 "$root" 2>/dev/null; do
    ps -axo pid=,ppid=,rss= | awk -v r="$root" -v t="$(date -u +%H:%M:%S)" '
      {p[$1]=$2; rss[$1]=$3; ids[NR]=$1}
      END{s[r]=1; ch=1; while(ch){ch=0; for(i in ids){id=ids[i]; if(!(id in s) && (p[id] in s)){s[id]=1; ch=1}}}
          tot=0; n=0; for(id in s){tot+=rss[id]; n++}; print t, tot, n}' >> "$F/build_rss.log"
    echo "$(date -u +%H:%M:%S) $(sysctl -n vm.loadavg) free+inactive+speculative GB $(vm_stat | awk '/page size/ {ps=$8} /Pages free/ {f=$3} /Pages inactive/ {i=$3} /Pages speculative/ {s=$3} END {printf "%.1f", (f+i+s)*ps/1e9}') $(ps -o rss=,pcpu= -p 45280 | awk '{printf "factor rss %.2f GiB cpu %s", $1/1048576, $2}')" >> "$F/build_load.log"
    sleep 15
  done
}
: > "$F/build_rss.log"
: > "$F/build_load.log"
cd $W
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, host $(hostname -s), $(git rev-parse HEAD)" > $L
echo "uv: $(command -v uv || echo absent)" >> $L
sample $$ &
SP=$!
echo "venv start $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $L
python3.14 -m venv $V >> $L 2>&1 || { echo "venv failed" >> $L; echo 1 > $F/build.exit; kill $SP; exit 1; }
source $V/bin/activate
echo "python $(python -V) $(which python)" >> $L
caffeinate -is nice -n 10 python -m pip install -r requirements.txt >> $L 2>&1 || { echo "pip install failed" >> $L; echo 1 > $F/build.exit; kill $SP; exit 1; }
PIP_NO_CACHE_DIR=1 python -m pip uninstall -y multidouble >> $L 2>&1
echo "venv end $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $L
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
echo "build start $(date -u '+%Y-%m-%d %H:%M:%S') UTC" >> $L
caffeinate -is /usr/bin/time -l nice -n 10 bash hp/build.sh >> $L 2>&1
rc=$?
echo "build end $(date -u '+%Y-%m-%d %H:%M:%S') UTC exit $rc" >> $L
(cd $W/hp && python -I -c "import hpkernel, multidouble; print('hpkernel.__file__ =', hpkernel.__file__); print('multidouble.__file__ =', multidouble.__file__)") >> $L 2>&1
echo $rc > $F/build.exit
kill $SP 2>/dev/null
