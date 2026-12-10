#!/bin/bash
# one D 8.x point, M 96, from its checkpoint: run_point.sh D KS (desk/d8x_M96.md)
D=$1; KS=$2
export PY=$HOME/Source/choptuik-main-0773/.venv/bin/python HP=$HOME/Source/choptuik-main-0773/hp LANES=1 THREADS=6 HOURS=14
export LIFT_ARGS="--kc=80 --ks=$KS --nodes=0.01,0.02,0.05,0.1,0.16,0.23,0.3,0.4,0.5,0.6,0.7 --jac=dd"
R=$HOME/Source/choptuik-large-d-raw; F=I1231-dh170c/d$D
mkdir -p $R/$F/inputs $R/$F/tools $R/$F/snap; cd $R/$F || exit 1
cp -n $R/I1231-dh170c/tools/*.sh tools/
case $D in 8.0) M64=m64_D8.0000.npz;; 8.059375) M64=m64_D8.0594.npz;; 8.1375) M64=m64_D8.1375.npz;; 8.2) M64=m64_D8.2000.npz;; esac
cp -n $R/I1231-dh170b/inputs/$M64 inputs/; echo "$D $M64 96" > inputs/list.txt; (cd inputs; sha256sum $M64 > SHA256SUMS)
$PY -c "import hpkernel; print('hpkernel', hpkernel.__file__)" > kernel.txt 2>&1
git -C $HP rev-parse HEAD >> kernel.txt; git -C $HP diff --cached --stat >> kernel.txt
( declare -A seen
  while :; do
    for f in $HP/data/lowD_states/lift1231*_D*_M96*ckpt.npz; do
      case $f in *D${D}*|*D8.0000*) ;; *) continue;; esac
      [ -e "$f" ] || continue
      m=$(stat -c %Y.%N "$f")
      [ "${seen[$f]:-}" = "$m" ] && continue
      seen[$f]=$m; sleep 1; cp -p "$f" "snap/$(basename "${f%.npz}")_$(date -u +%H%M%S).npz"
    done
    sleep 1
  done ) &
SN=$!
bash tools/lowd_lift.sh $R $F
echo "rc $? $(date -u '+%F %T')" >> step.exit
kill $SN
