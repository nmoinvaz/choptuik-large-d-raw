#!/bin/bash
# hp build for #1153's M 384 track on macm3: low-memory recipe, tree RSS sampled, wall and peak recorded.
set -uo pipefail
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
source $HOME/Source/venv-macm3-i1153/bin/activate
cd $HOME/Source/choptuik-i1153m3
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
sample() {
  local root=$1
  while kill -0 "$root" 2>/dev/null; do
    ps -axo pid=,ppid=,rss= | awk -v r="$root" -v t="$(date -u +%H:%M:%S)" '
      {p[$1]=$2; rss[$1]=$3; ids[NR]=$1}
      END{s[r]=1; ch=1; while(ch){ch=0; for(i in ids){id=ids[i]; if(!(id in s) && (p[id] in s)){s[id]=1; ch=1}}}
          tot=0; n=0; for(id in s){tot+=rss[id]; n++}; print t, tot, n}' >> "$F/build_rss.log"
    sleep 15
  done
}
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, awake-clock caffeinate -is, host $(hostname -s), $(git rev-parse HEAD)" > "$F/build.log"
: > "$F/build_rss.log"
sample $$ &
SP=$!
caffeinate -is /usr/bin/time -l nice -n 10 bash hp/build.sh >> "$F/build.log" 2>&1
rc=$?
(cd $HOME/Source/choptuik-i1153m3/hp && python -c "import hpkernel, multidouble; print('hpkernel.__file__ =', hpkernel.__file__); print('multidouble.__file__ =', multidouble.__file__)") >> "$F/build.log" 2>&1
echo "end $(date -u '+%Y-%m-%d %H:%M:%S') UTC exit $rc" >> "$F/build.log"
echo $rc > "$F/build.exit"
kill $SP 2>/dev/null
