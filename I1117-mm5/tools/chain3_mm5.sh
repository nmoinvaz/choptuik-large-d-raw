#!/bin/bash
# #1117 on mm5 after the control (h5_ctl), one run after another on 2 threads, each under its own cap: B7 (h7 from run
# B's h5 state, the preconditioner saved beside it loaded by --nk_pc auto: a restart, and reuse across harmonics),
# then criterion 3's A13 (chord-free) and B13 (Newton-Krylov, difference jvp) from the ladder's h11 state
{
C=/Users/nathan/Source/choptuik-i1117
R=/Users/nathan/Source/raw-i1117/I1117-mm5
J=$C/nkjob_mm5.sh
O="--kmax 13 --jac qd --res od --tol 1e-48 --tol_h 1e-60 --ddelta 1e-42 --threads 2 --outer 8 --inner_chord 0"
# the control's wrapper was lost when the first chain was replaced (23:06 UTC): wait for its python to exit
while pgrep -f "h5_ctl --harm 5" > /dev/null; do sleep 30; done
grep -q "^end " $R/h5_ctl/rls.log || date -u "+end %Y-%m-%d %H:%M:%S UTC (python exited; its wrapper was lost, rc unknown)" >> $R/h5_ctl/rls.log
mkdir -p $R/h7_B $R/h13_A $R/h13_B
bash $J $C/hp 3h $R/h7_B/rls.log form_s.py release_ls $R/h5_B/release_ls_h5_D1291.0000.npz $R/h7_B --harm 7 $O \
  --inner nk --target nk --nk_jvp diff
bash $J $C/hp_ref 6h $R/h13_A/rls.log form_s.py release_ls $R/inputs/D1291_release_ls_h11_D1291.0000.npz $R/h13_A \
  --harm 13 $O
bash $J $C/hp 4h $R/h13_B/rls.log form_s.py release_ls $R/inputs/D1291_release_ls_h11_D1291.0000.npz $R/h13_B \
  --harm 13 $O --inner nk --target nk --nk_jvp diff
echo "chain2 done $(date -u +%H:%M:%S)"
exit
}
