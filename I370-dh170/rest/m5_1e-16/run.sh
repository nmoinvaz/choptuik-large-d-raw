#!/bin/bash
# M = 5, sub-box 1e-16, current code (main 619b84aa), exact-form B. I97's command, plus --x = the box's p (the centre guard) and --save-B.
cd $HOME/Source/choptuik-370rest/solver/proof || exit 1
O=$HOME/Source/raw-i1162/I370-dh170/rest/m5_1e-16
date -u '+%Y-%m-%d %H:%M:%S' > $O/start
OPENBLAS_NUM_THREADS=1 nice -n 10 $HOME/Source/choptuik-large-d/.venv/bin/python -u lemma6_jump_M.py --M=5 --box=/home/nathan/Source/raw-i1162/I97-macm3/A_M2_6a_M5_sub1e-16.json --x=2.7185791892117424129838364801284328088346127237383,0.99922840320656778341382852244561290493008493287400,0.14920357491144750568385993252030607895883448797542,0.014719052490251352880370993221847567330326070847323,0.0084053469057616610717371606774095980018242241353148,0.0014703451815915780267358143174281560008811122540642 --rp=0.08 --k=20 --verbose --save-B=$O/B.json --json=$O/cert.json > $O/run.log 2>&1
echo $? > $O/rc
date -u '+%Y-%m-%d %H:%M:%S' > $O/end
