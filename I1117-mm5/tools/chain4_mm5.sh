#!/bin/bash
# #1117 on mm5 after chain3: the M 48 pair, h15 from the ladder tail's released h13 state at D 1291 (raw
# I1098-mm5/ladder/D1291/tail, M 48, kmax 23 here): A15 (the tail's qq target steps, chord-free inner solves) and B15
# (Newton-Krylov, difference jvp), each under its own cap
{
C=/Users/nathan/Source/choptuik-i1117
R=/Users/nathan/Source/raw-i1117/I1117-mm5
J=$C/nkjob_mm5.sh
S=$R/inputs/D1291_M48_release_ls_h13_D1291.0000.npz
O="--kmax 23 --jac_by 15:qq --res od --tol 1e-48 --tol_h 1e-60 --ddelta 1e-42 --threads 2 --outer 8 --inner_chord 0"
while pgrep -f "chain3_mm5.sh" > /dev/null; do sleep 30; done
mkdir -p $R/h15M48_A $R/h15M48_B
bash $J $C/hp_ref 6h $R/h15M48_A/rls.log form_s.py release_ls $S $R/h15M48_A --harm 15 $O
bash $J $C/hp 4h $R/h15M48_B/rls.log form_s.py release_ls $S $R/h15M48_B --harm 15 $O --inner nk --target nk --nk_jvp diff
echo "chain4 done $(date -u +%H:%M:%S)"
exit
}
