#!/bin/bash
# #1117 on mm5, one run after another on 2 threads, each under its own cap: the control of criterion 4 (run B's options
# with --nk_mutate delta), then criterion 3's runs A13 (chord-free) and B13 (Newton-Krylov, difference jvp) from the
# ladder's h11 state
{
C=/Users/nathan/Source/choptuik-i1117
R=/Users/nathan/Source/raw-i1117/I1117-mm5
J=$C/nkjob_mm5.sh
O="--kmax 13 --jac qd --res od --tol 1e-48 --tol_h 1e-60 --ddelta 1e-42 --threads 2 --outer 8 --inner_chord 0"
while ! grep -q "^end " $R/h5_B/rls.log; do sleep 30; done
mkdir -p $R/h5_ctl $R/h13_A $R/h13_B
bash $J $C/hp 2h $R/h5_ctl/rls.log form_s.py release_ls $R/inputs/D1291_jump_s_D1291.0000.npz $R/h5_ctl --harm 5 $O \
  --inner nk --target nk --nk_jvp diff --nk_mutate delta
bash $J $C/hp_ref 6h $R/h13_A/rls.log form_s.py release_ls $R/inputs/D1291_release_ls_h11_D1291.0000.npz $R/h13_A \
  --harm 13 $O
bash $J $C/hp 4h $R/h13_B/rls.log form_s.py release_ls $R/inputs/D1291_release_ls_h11_D1291.0000.npz $R/h13_B \
  --harm 13 $O --inner nk --target nk --nk_jvp diff
echo "chain done $(date -u +%H:%M:%S)"
exit
}
