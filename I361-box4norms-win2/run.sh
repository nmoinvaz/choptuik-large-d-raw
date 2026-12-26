export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONIOENCODING=utf-8
O=/d/choptuik-box4norms-out; P=/c/Users/nathan/Source/venv-i1239/Scripts/python.exe; S=D:/choptuik-361box4-out/box4
r() { n=$1; shift; "$P" -B D:/choptuik-box4check/solver/inner_conv/nk_box_norms.py $S $S --code=D:/choptuik-box4code/solver/inner_conv "$@" > $O/$n.log 2>&1; echo "$n rc $? $(date -u +%T)" >> $O/run.rc; }
r ctl --nodes=5 --mutate=ulp & r a --nodes=5,6,18,19,20 & r b --nodes=25,31,34,38,47 & wait
echo "norms end" >> $O/run.rc
