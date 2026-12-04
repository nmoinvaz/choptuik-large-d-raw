#!/bin/bash
{
set -u
exec > $HOME/Source/rz-checks.log 2>&1
date -u '+start %F %T UTC'
RAW=$HOME/Source/raw-wt-i1169; I=$RAW/I1169-dh170
cd $RAW && git fetch -q origin && git checkout -q --detach origin/main || exit 1
ls $I/resample/ref_resample_exact.json || exit 1
W=$HOME/Source/choptuik-rz; cd $HOME/Source/choptuik-large-d && git fetch -q origin || exit 1
[ -e $W ] || git worktree add -q --detach $W origin/hp/resample-exact || exit 1
cd $W && git log --oneline -1
# a copy of the 6.8.0 venv, so venv-md680 keeps main's driver
[ -e $HOME/venv-rz ] || cp -R $HOME/venv-md680 $HOME/venv-rz || exit 1
PY=$HOME/venv-rz/bin/python
D=$($PY -c 'import hpkernel,os;print(os.path.dirname(hpkernel.__file__))'); echo "hpkernel dir $D"
case "$D" in $HOME/venv-rz/*) ;; *) echo "hpkernel not in venv-rz"; exit 1;; esac
cp hp/python/hpkernel/driver.py "$D/driver.py" || exit 1
cd hp && export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
nice -n 10 $PY -I resample_check.py > $HOME/Source/rz-check.out 2>&1; echo "resample_check rc $?"; grep -E 'sha256|PASS|FAIL' $HOME/Source/rz-check.out | tail -8
nice -n 10 $PY highm_check.py ref --Ms=8,16,32,48,64,80,96,128 --compare=$I/resample/ref_resample_exact.json > $HOME/Source/rz-ref.out 2>&1; echo "ref exact rc $?"; head -1 $HOME/Source/rz-ref.out; tail -1 $HOME/Source/rz-ref.out
nice -n 10 $PY highm_check.py ref --Ms=8,16,32,48,64,80,96,128 --resample=numpy --compare=$I/resample/ref_resample_exact.json > $HOME/Source/rz-ref-np.out 2>&1; echo "ref numpy control rc $?"; tail -1 $HOME/Source/rz-ref-np.out
date -u '+rz checks done %F %T UTC'
exit
}
