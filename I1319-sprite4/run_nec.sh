#!/bin/bash
# usage: run_nec.sh [--mutate=X]
cd ~/w1319
S=~/states1150
PY="nice -n 10 $HOME/venv/bin/python -I hp/nec_angle.py"
while read -r a b; do
  $PY $S/$a --second $S/$b --table hp/data/nec_angle.csv "$@"
  echo "rc=$?"
done <<LIST
I945-win2_leg_states_lowD343_D3.043150_M384.npz I945-win2_leg_states_lowD343_D3.043150_M320.npz
T45-win_hp_data_lowD_states_d4hm15_D4.0000_M192.npz T45-win_hp_data_lowD_states_d4hm15_D4.0000_M128.npz
T79-win_m64_D8.0000.npz T79-win_down_D8.0000.npz
I1098-mac-a_ladder_records_D250_release_ls_h31_D250.0000.npz I1088-mac-a_form_s_j250_held_jump_s_D250.0000.npz
I1098-mac-a_ladder_records_D1000_release_ls_h31_D1000.0000.npz I1098-dh610_budget1000_base_release_ls_h13_D1000.0000.npz
LIST
