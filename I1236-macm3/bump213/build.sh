#!/bin/bash
# hp build of commit 213ce8e13 for the bump check: low-memory recipe, symbols kept, tree RSS sampled, wall and peak recorded.
set -uo pipefail
F=$HOME/Source/raw-i1236-read/I1236-macm3/bump213
source $HOME/Source/venv-macm3-i1236/bin/activate
export PATH=$HOME/.cargo/bin:$PATH
cd $HOME/Source/choptuik-i1236m3
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16 CARGO_PROFILE_RELEASE_STRIP=false
sample() {
  local root=$1
  while kill -0 "$root" 2>/dev/null; do
    ps -axo pid=,ppid=,rss= | awk -v r="$root" -v t="$(date -u +%H:%M:%S)" '
      {p[$1]=$2; rss[$1]=$3; ids[NR]=$1}
      END{s[r]=1; ch=1; while(ch){ch=0; for(i in ids){id=ids[i]; if(!(id in s) && (p[id] in s)){s[id]=1; ch=1}}}
          tot=0; n=0; for(id in s){tot+=rss[id]; n++}; print t, tot, n}' >> "$F/logs/build_rss.log"
    sleep 15
  done
}
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, caffeinate -is, host $(hostname -s), $(git rev-parse HEAD), rustc $(rustc --version)" > "$F/logs/build.log"
: > "$F/logs/build_rss.log"
sample $$ &
SP=$!
pip uninstall -y multidouble >> "$F/logs/build.log" 2>&1
caffeinate -is /usr/bin/time -l nice -n 10 bash hp/build.sh >> "$F/logs/build.log" 2>&1
rc=$?
(cd hp && python -c "import hpkernel, multidouble; print('hpkernel.__file__ =', hpkernel.__file__); print('multidouble.__file__ =', multidouble.__file__)") >> "$F/logs/build.log" 2>&1
echo "end $(date -u '+%Y-%m-%d %H:%M:%S') UTC exit $rc" >> "$F/logs/build.log"
echo $rc > "$F/logs/build.exit"
kill $SP 2>/dev/null
