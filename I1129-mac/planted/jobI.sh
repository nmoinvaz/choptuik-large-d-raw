#!/bin/bash
{
cd "$(dirname "$0")"
ST=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad/states
R() { tag=$1; shift; echo "== $tag start $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; nice -n 10 /Users/nathan/venv-314/bin/python interior_mp.py "$@" --json=$tag.json > $tag.log 2>&1; echo "== $tag rc $? end $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt; }
R interior_D1000_fm0 D1000_kc240_xl_fm0.npz --K=380
R interior_D1000_fm0_mut_n D1000_kc240_xl_fm0.npz --K=380 --mutate=n
R interior_D20000_fm0 D20000_kc120_xl_fm0.npz --K=150
R interior_D20000_h13 $ST/I1098-mm5_ladder_D20000_tail_h13_M48.npz --K=150
R interior_D1000_ladder $ST/D1000.npz --K=380
R interior_D2000 $ST/I1098-mac-a_ladder_records_D2000_release_ls_h25_D2000.0000.npz --K=240
R interior_D4000 $ST/I1098-mac-a_ladder_records_D4000_release_ls_h23_D4000.0000.npz --K=190
R interior_D8000 $ST/I1098-mac-a_ladder_records_D8000_release_ls_h23_D8000.0000.npz --K=160
R interior_D10000_M32 $ST/I1088-mac-a_form_s_ks_scan_D10000_converged_step.npz --K=150
echo "== jobI done $(date -u '+%Y-%m-%d %H:%M:%S')" >> runs_i.txt
exit
}
