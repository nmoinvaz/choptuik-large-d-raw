# t LABEL DIR EXPECTED_RC cmd...  : runs cmd in DIR at nice 10, 20 min cap, logs to $OUT/LABEL.log, appends a row to $OUT/results.tsv
S=/tmp/claude-1000/-home-nathan-Source-choptuik-large-d/16c44757-acbf-4043-aa1c-562de3859f04/scratchpad
OUT=$S/n1071/st; PY=~/Source/venv-1169/bin/python; W=~/Source/choptuik-1071n; SD=$S/n1071/sing
t() { local l=$1 d=$2 e=$3; shift 3; local a=$(date +%s)
  ( cd $W/$d && PYTHONPATH= timeout 1200 nice -n 10 "$@" ) > $OUT/$l.log 2>&1; local rc=$?
  local ok=; [ $rc -eq $e ] && ok=as-documented || ok=DIFFERENT
  printf '%s\t%s\texpected %s\tgot %s\t%s s\t%s\n' "$l" "$d" "$e" "$rc" "$(( $(date +%s)-a ))" "$ok" >> $OUT/results.tsv; }
