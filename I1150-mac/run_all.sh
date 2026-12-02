#!/bin/bash
# all states, the flip3 control and the recursion mutation, one process at nice 10
{
set -u
PY=${PY:-/Users/nathan/venv-314/bin/python}
cd "$(dirname "$0")"
: > runs.jsonl; : > flip3.jsonl; : > mutate_rec.jsonl
for f in I945-win2_leg_states_lowD343_D3.043150_M384 I945-win2_leg_states_lowD343_D3.043150_M320 \
         T39-win_hp_data_lowD_states_lowDvh_D3.5000_M128 T35-win_hp_data_lowD_states_lowDvh_D3.5000_M80 \
         T45-win_hp_data_lowD_states_d4hm15_D4.0000_M192 T45-win_hp_data_lowD_states_d4hm15_D4.0000_M128 \
         T79-win_m64_D5.0000 T79-win_down_D5.0000 T79-win_m64_D8.0000 T79-win_down_D8.0000 \
         I254-mac_states_up2_D20.0437_M48 I1088-mac-a_form_s_states_s_D20.0437 I254-mac_states_up7_D40.0201_M48_kf13 \
         T138-win2_chain_anm_pin3_D85.0000 I1098-mac-a_ladder_records_D250_release_ls_h31_D250.0000 \
         I1088-mac-a_form_s_j250_held_jump_s_D250.0000 I1098-mac-a_ladder_records_D1000_release_ls_h31_D1000.0000 \
         I1098-dh610_budget1000_base_release_ls_h13_D1000.0000; do
  nice -n 10 $PY -I nec_angle.py states/$f.npz >> runs.jsonl; echo "$f exit $?"
  nice -n 10 $PY -I nec_angle.py states/$f.npz --flip3 >> flip3.jsonl; echo "$f flip3 exit $?"
  nice -n 10 $PY -I nec_angle.py states/$f.npz --mutate=rec >> mutate_rec.jsonl; echo "$f mutate=rec exit $?"
done
echo done
exit
}
