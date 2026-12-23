cd ~/Source/i1239-ctl/hp || exit 1
O=~/Source/out-1239lm; mkdir -p $O; P=~/Source/venv-i1239ctl/bin/python; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
git log -1 --format='%h %s' > $O/env.txt; $P -c "import hpkernel;print(hpkernel.__file__)" >> $O/env.txt; grep -n "multi" Cargo.toml | head -5 >> $O/env.txt
r() { n=$1; shift; s=$(date +%s); nice -n 19 $P lm_check.py --threads=1 "$@" > $O/$n.log 2>&1; echo "$n rc $? $(( $(date +%s) - s )) s" >> $O/exits.txt; }
: > $O/exits.txt
r delta --cases=delta & r far --cases=far & r jac --cases=delta --mutate=jac & r state --cases=delta --mutate=state & r statefar --cases=far --mutate=state & wait
echo done >> $O/exits.txt
