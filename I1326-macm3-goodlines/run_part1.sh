#!/bin/zsh
# every part 1 run, from hp/; one log, each command with its exit code
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Source/choptuik-1326gl/choptuik-large-d/hp
P=/Users/nathan/Source/venv-1274/bin/python
R=/Users/nathan/Source/choptuik-large-d-raw
O=/Users/nathan/Source/out-1326gl/p1
mkdir -p $O
run() {
  print -r -- "\$ $*"
  nice -n 10 $P "$@" 2>&1
  print -r -- "exit $?"
}
date -u '+start %Y-%m-%d %H:%M:%S UTC'
git -C $R show origin/main:I1231-macm3e/states/lift1231e_D7.5000_M96.npz > $O/first.npz
git -C $R show origin/main:I1326-dh370/scan/full/lift/M64_knone_D7.5_d5/jump_s_D7.5000.npz > $O/second_s.npz
run good_lines.py made $O/patch.npz
run good_lines.py made $O/closed.npz --closed
run good_lines_col.py planted $O/planted.npz
run good_lines_col.py field $O/second_s.npz $O/second.npz
run good_lines_col.py field $O/first.npz $O/first_field.npz
for n in planted patch closed second first_field; do
  run good_lines.py check $O/$n.npz --lines=$O/${n}_lines.npz
done
run good_lines.py check $O/patch.npz --mutate=straight
run good_lines_col.py solve $O/planted.npz --exact --against=$O/planted_lines.npz
for n in patch closed second first_field; do
  run good_lines_col.py solve $O/$n.npz --against=$O/${n}_lines.npz
done
run good_lines_col.py solve $O/patch.npz --against=$O/patch_lines.npz --mutate=half
run good_lines_col.py solve $O/patch.npz --against=$O/patch_lines.npz --mutate=sign
run good_lines_col.py solve $O/planted.npz --exact --mutate=coarse
for n in planted patch second; do
  run good_lines_col.py fine $O/$n.npz $O/${n}_fine.npz
  run good_lines.py check $O/${n}_fine.npz --lines=$O/${n}_fine_lines.npz
  run good_lines_col.py solve $O/${n}_fine.npz --against=$O/${n}_fine_lines.npz
done
run good_lines_col.py nyquist $O/second.npz
run good_lines_col.py nyquist $O/patch.npz
run good_lines_col.py nyquist $O/first_field.npz
date -u '+end %Y-%m-%d %H:%M:%S UTC'
