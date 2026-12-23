#!/bin/zsh
cd ~/w366v/solver/proof
set -x
nice -n 10 ~/venv/bin/python b5_jump.py --cont --b5=b5_bounds_k0.3_Z0.0092_rp0.141.json --label=b5_labelflow_path_u0.00919681.json --ustar=0.00919681 \
   --h8log=b8m_h8_K4_L73.89_d0_1e7_zb0.0092.json --flow=b5_flow_cont_path_Kf_L79_u0.00919681.json --json=b5_jump_cont_path_Kf_L79_u0.00919681.json; echo "b5_jump Kf exit $?"
nice -n 10 ~/venv/bin/python b5_jump.py --cont --b5=b5_bounds_k0.3_Z0.0092_rp0.141.json --label=b5_labelflow_path_u0.00919681.json --ustar=0.00919681 \
   --h8log=b8m_h8_K4_L73.89_d0_1e7_zb0.0092.json --flow=b5_flow_cont_path_L79_u0.00919681.json --json=b5_jump_cont_path_L79_u0.00919681.json; echo "b5_jump poly exit $?"
nice -n 10 ~/venv/bin/python b7_ift.py --rp=0.141 --adj=b7_adjoint_u0.00919681.json --label=b5_labelflow_path_u0.00919681.json \
   --jump=b5_jump_cont_path_Kf_L79_u0.00919681.json --ce_deriv=b5_jump_cont_path_L79_u0.00919681.json --step=5 --json=b7_ift_cont_path_Kf_L79_u0.00919681.json; echo "b7_ift exit $?"
