#!/bin/bash
{
# T2 amendment 3's jobs (hp/trackb2/PLAN.md): P the planted test, A D 10^3 + inside + r_c-fixed control, B D 4·10^3 + x0 in x
SP=/private/tmp/claude-501/-Users-nathan-Source-choptuik-1148/f77333eb-787d-4b38-b39b-58fe72e33e37/scratchpad
R=$SP/raw1148/I1148-mac/t2x
PY=/Users/nathan/venv-314/bin/python3
cd /Users/nathan/Source/choptuik-1148/hp/trackb2 || exit 1
c=$(git rev-parse --short HEAD)
mkdir -p "$R"
run() {
  name=$1; shift
  { date -u '+%Y-%m-%d %H:%M start'; echo "$c"; timeout 5400 nice -n 10 $PY -u t2_atstar.py "$@" --out="$R"; echo "exit $?"; date -u '+%Y-%m-%d %H:%M end'; } > "$R/atstar_$name.log" 2>&1
}
case "$1" in
  P) run planted --planted; run planted_curv --planted --mutate=curv ;;
  A) run D1000 --D=1000
     run D1000_inside --D=1000 --mutate=inside
     cap=$($PY -c "import json; print(int(2.5 * json.load(open('$R/atstar_D1000.json'))['cost_cpu_s'] + 60))")
     { date -u '+%Y-%m-%d %H:%M start'; echo "$c, CPU cap ${cap} s"; (ulimit -t "$cap"; exec timeout $((6 * cap)) nice -n 10 $PY -u t2_atstar.py --D=4000 --rc=0.7 --only=cost --out="$R"); echo "exit $?"; date -u '+%Y-%m-%d %H:%M end'; } > "$R/atstar_D4000_rc0.7.log" 2>&1 ;;
  B) run D4000 --D=4000
     run D4000_xi10.09995 --D=4000 --xi1=0.09995 ;;
esac
exit
}
