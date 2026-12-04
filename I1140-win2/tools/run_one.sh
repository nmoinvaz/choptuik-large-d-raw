#!/bin/bash
# run_one.sh KIND NAME: band0_s.py (hp's 2 pi and hp's d/dtheta matrices, as the #1126 step-4 runs) and join_s.py on one state, with the profile_s.py of
# main (KIND old: no - omega D_e 1 term) or of wip/i1140 (KIND new). The commands of I1126-mac/join/jobHP.log and notes/FACTORED_FORM_S.md.
export PYTHONUTF8=1 OMP_NUM_THREADS=1
S=/c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/i1140
PY=C:/Users/nathan/Source/venv-md670/Scripts/python.exe
kind=$1; name=$2
case $kind in old) code=/d/choptuik-i1167-main/solver/factored_s;; new) code=/d/choptuik-i1167/solver/factored_s;; *) exit 2;; esac
case $name in
  D1000)   fref=2.3077279053369697e-53; held=33:47;;
  D2000)   fref=2.529287472347873e-57;  held=27:47;;
  D4000)   fref=6.183441478916531e-52;  held=25:47;;
  D8000)   fref=3.575562653480905e-59;  held=25:47;;
  D10000)  fref=6.434494587845159e-25;  held=5:31;;
  D20000s) fref=4.576656109467087e-38;  held=13:47;;
esac
out=$S/runs/$kind; mkdir -p $out
MOB=$(cygpath -m $S/mob)
cd $code || exit 1
t0=$(date +%s)
$PY band0_s.py $(cygpath -m $S/states/$name.npz) --mobius $MOB --K 230 --hmob 1 --dps 80 --two_pi dd --dmat hp --coef $(cygpath -m $out)/${name}_A0.npz --out $(cygpath -m $out)/${name}_band0.json > $out/${name}_band0.log 2>&1
echo "band0 $kind $name exit $? $(( $(date +%s)-t0 )) s" >> $out/_exits.txt
$PY join_s.py $(cygpath -m $S/states/$name.npz) --coef $(cygpath -m $out)/${name}_A0.npz --fref $fref --held $held --out $(cygpath -m $out)/${name}_join.json > $out/${name}_join.log 2>&1
echo "join $kind $name exit $? $(( $(date +%s)-t0 )) s" >> $out/_exits.txt
