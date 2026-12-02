#!/bin/bash
{
# run T2 amendment (a)'s jobs in sequence: each argument is D:bits:mutate, or t1repro, or gain4
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-1148/f77333eb-787d-4b38-b39b-58fe72e33e37/scratchpad
R=$SP/raw1148/I1148-mac/t2a
PY=/Users/nathan/venv-314/bin/python3
cd /Users/nathan/Source/choptuik-1148/hp/trackb2 || exit 1
for job in "$@"; do
  if [ "$job" = t1repro ]; then
    c=$(git rev-parse --short HEAD)
    out=$SP/raw1148/I1148-mac/t1/repro_$c
    mkdir -p "$out"
    { date -u '+%Y-%m-%d %H:%M start'; echo "$c"; timeout 7200 nice -n 10 $PY -u t1_free.py --parts=1 --out="$out"; echo "exit $?"; date -u '+%Y-%m-%d %H:%M end'; } > "$out/t1_repro.log" 2>&1
    continue
  fi
  if [ "$job" = gain4 ]; then
    { date -u '+%Y-%m-%d %H:%M start (hp/trackb2 at '"$(git rev-parse --short HEAD)"')'; (cd "$SP" && timeout 3600 nice -n 10 $PY -u "$SP/t2gain4.py"); echo "exit $?"; date -u '+%Y-%m-%d %H:%M end'; } > "$SP/raw1148/I1148-mac/t2/diag/t2gain4.out" 2>&1
    continue
  fi
  IFS=: read -r D B M <<< "$job"
  L=$R/t2_D${D}_b${B}${M:+_$M}.log
  { date -u '+%Y-%m-%d %H:%M start'; git rev-parse --short HEAD; timeout 21600 nice -n 10 $PY -u t2_mms.py --D="$D" --bits="$B" --start=1e-20 ${M:+--mutate=$M} --out="$R"; echo "exit $?"; date -u '+%Y-%m-%d %H:%M end'; } > "$L" 2>&1
done
exit
}
