#!/bin/bash
{
exec > $HOME/Source/rz-head.log 2>&1
cd $HOME/Source/choptuik-rz && git fetch -q origin && git checkout -q --detach origin/hp/resample-exact && git log --oneline -1
PY=$HOME/venv-rz/bin/python
D=$($PY -c 'import hpkernel,os;print(os.path.dirname(hpkernel.__file__))'); case "$D" in $HOME/venv-rz/*) ;; *) echo bad; exit 1;; esac
cp hp/python/hpkernel/driver.py "$D/driver.py" && cd hp && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 10 $PY -I resample_check.py > $HOME/Source/rz-head-check.out 2>&1; echo "resample_check rc $?"; grep -o 'sha256 [0-9a-f]*' $HOME/Source/rz-head-check.out | tail -5; tail -1 $HOME/Source/rz-head-check.out
nice -n 10 $PY highm_check.py ref --Ms=8,16,32 --compare=$HOME/Source/raw-wt-i1169/I1169-dh170/resample/ref_resample_exact.json > $HOME/Source/rz-head-ref.out 2>&1; echo "ref rc $?"; head -1 $HOME/Source/rz-head-ref.out | cut -c1-80; tail -1 $HOME/Source/rz-head-ref.out
echo "rz head done"
exit
}
