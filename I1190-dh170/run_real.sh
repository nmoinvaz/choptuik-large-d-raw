#!/bin/bash
# run_real.sh HP_DIR OUTDIR [sing_types args]: the real fits of I1098's README (ratscan and taylor at four cuts, reach at
# D >= 36) on data_main.json. before: pass --kinds=ladder,dd (no qd rows); main and fix: no extra args, with HP_DIR a
# checkout of main or of wip/i1190, whose sigma_eff sets the quad-double rows' sigma. RUNNER=run_err.py: sigma of the
# qd rows set to their err alone.
set -u
hp=$1; out=$2; shift 2
xargs_=("$@")
here=$(cd "$(dirname "$0")" && pwd)
PY=${PY:-$HOME/Source/choptuik-1169-bump-venv/bin/python}
RUNNER=${RUNNER:-sing_types.py}
export OPENBLAS_NUM_THREADS=1
mkdir -p "$out"
cd "$hp" || exit 1
c="--thin_dd=120 --Ms=2,3,4,5,6"
for cfg in "16 up6" "20 up6" "25 up6" "36 none"; do
  set -- $cfg; D=$1; drop=$2
  tag=D$D; drp=""
  if [ "$drop" != none ]; then tag=${tag}x; drp="--drop_runs=$drop"; fi
  nice -n 10 $PY $RUNNER ratscan "$here/data_main.json" $c --Dmin=$D $drp --extra=1 "${xargs_[@]}" --out="$out/ratscan_$tag.json" > "$out/ratscan_$tag.log" 2>&1
  nice -n 10 $PY $RUNNER taylor "$here/data_main.json" $c --Dmin=$D $drp --K=14 "${xargs_[@]}" --out="$out/taylor_$tag.json" > "$out/taylor_$tag.log" 2>&1
done
nice -n 10 $PY $RUNNER reach "$here/data_main.json" $c --Dmin=36 --extra=2 "${xargs_[@]}" --out="$out/reach_D36.json" > "$out/reach_D36.log" 2>&1
echo done
