# R, from hp/ of the worktree
R=~/Source/raw-i1092; O=$R/I1092-mac/r; P=~/Source/venv-md720/bin/python; ST=$R/I1087-mm5/D263/tail/release_ls_h23_D263.0000.npz
nice -n 10 $P nnlo_seed.py relayout --state=$ST --x=0.7035589258590665 > $O/relayout.log 2>&1; echo "relayout exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py relayout --state=$ST --x=0.7035589258590665 --mutate=keep > $O/relayout_keep.log 2>&1; echo "relayout --mutate=keep exit $?" >> $O/exits.txt
# second run, after the first failed (the D 263.0 state rounded to float64 is at 1.6e-8 on its own nodes): the move kept in double-double
nice -n 10 $P nnlo_seed.py relayout --state=$ST --x=0.7035589258590665 > $O/relayout.log 2>&1; echo "relayout exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py relayout --state=$ST --x=0.7035589258590665 --dd=1 > $O/relayout_dd.log 2>&1; echo "relayout --dd=1 exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py relayout --state=$ST --x=0.7035589258590665 --dd=1 --mutate=keep > $O/relayout_dd_keep.log 2>&1; echo "relayout --dd=1 --mutate=keep exit $?" >> $O/exits.txt
# third run, the same with the residual's blocks named by form_s.blocks_s (centre, segments, horizon)
nice -n 10 $P nnlo_seed.py relayout --state=$ST --x=0.7035589258590665 > $O/relayout.log 2>&1; echo "relayout exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py relayout --state=$ST --x=0.7035589258590665 --dd=1 > $O/relayout_dd.log 2>&1; echo "relayout --dd=1 exit $?" >> $O/exits.txt
nice -n 10 $P nnlo_seed.py relayout --state=$ST --x=0.7035589258590665 --dd=1 --mutate=keep > $O/relayout_dd_keep.log 2>&1; echo "relayout --dd=1 --mutate=keep exit $?" >> $O/exits.txt
