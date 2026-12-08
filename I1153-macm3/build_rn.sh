#!/bin/bash
# #1153 M 384 on macm3, t5's option (b): hp build of main cb6c9ab96 (holds the re-noded chart) for the D 3.028 seed check.
# Low-memory recipe (no fat LTO, 16 codegen units), nice 10, tree RSS sampled every 15 s. Venv: venv-macm3-i1153b.
set -uo pipefail
export PATH=$HOME/.cargo/bin:$PATH
F=$HOME/Source/choptuik-large-d-raw-i1153/I1153-macm3
source $HOME/Source/venv-macm3-i1153b/bin/activate
cd $HOME/Source/choptuik-i1153m3b
export CARGO_PROFILE_RELEASE_LTO=false CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
sample() {
  local root=$1
  while kill -0 "$root" 2>/dev/null; do
    ps -axo pid=,ppid=,rss= | awk -v r="$root" -v t="$(date -u +%H:%M:%S)" '
      {p[$1]=$2; rss[$1]=$3; ids[NR]=$1}
      END{s[r]=1; ch=1; while(ch){ch=0; for(i in ids){id=ids[i]; if(!(id in s) && (p[id] in s)){s[id]=1; ch=1}}}
          tot=0; n=0; for(id in s){tot+=rss[id]; n++}; print t, tot, n}' >> "$F/rn/build_rss.log"
    sleep 15
  done
}
echo "start $(date -u '+%Y-%m-%d %H:%M:%S') UTC, host $(hostname -s), $(git rev-parse HEAD)" > "$F/rn/build.log"
: > "$F/rn/build_rss.log"
sample $$ &
SP=$!
caffeinate -is /usr/bin/time -l nice -n 10 bash hp/build.sh >> "$F/rn/build.log" 2>&1
rc=$?
(cd $HOME/Source/choptuik-i1153m3b/hp && python -c "import hpkernel, multidouble; print('hpkernel.__file__ =', hpkernel.__file__); print('multidouble.__file__ =', multidouble.__file__)") >> "$F/rn/build.log" 2>&1
echo "end $(date -u '+%Y-%m-%d %H:%M:%S') UTC exit $rc" >> "$F/rn/build.log"
echo $rc > "$F/rn/build.exit"
kill $SP 2>/dev/null
