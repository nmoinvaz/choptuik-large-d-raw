# kf19.sh THREADS D...: gamma on form S's releases at kfreeze 19, one after another; g19_D<D>.jsonl and .log each, exit codes in kf19.log
export PYTHONUTF8=1 HP_HORIZON_RELAXED=1; cd /d/choptuik-forms-rate/hp; P=~/Source/venv-forms-rate/Scripts/python.exe; O=/d/choptuik-count-out
t=$1; shift
for d in "$@"; do
  f=$(ls $O/lad23/release_ls_h*_D$d.0000.npz); l=$(awk -v d=$d '$1==d{print $2}' $O/starts19.txt)
  [ -n "$l" ] || { echo "D $d: no start" | tee -a $O/kf19.log; exit 2; }
  $P form_s_gamma.py run $O/g19_D$d.jsonl $f --threads=$t --kfreeze=19 --zero=lin --start=$l --dlam=2e-8 > $O/g19_D$d.log 2>&1
  echo "D $d rc $? $(date -u +%H:%M:%S)" | tee -a $O/kf19.log
done
