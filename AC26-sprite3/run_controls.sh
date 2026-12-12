#!/bin/bash
# runs every control with its exit code recorded; table in ~/outac26/controls/TABLE.txt
source ~/venv/bin/activate
cd ~/wac26
C=<out>/centre_f1.json
S=solver/proof/wavemap_f1_enclose.py
O=<out>/controls
: > $O/TABLE.txt
run() {   # name expected-exit args...
  name=$1; want=$2; shift 2
  nice -n 10 python3 $S "$@" > $O/$name.log 2>&1
  rc=$?
  echo "$name | want exit $want | got exit $rc | $([ "$rc" = "$want" ] && echo OK || echo MISMATCH) | python3 $S $*" >> $O/TABLE.txt
}
run P0_selftest 0 selftest
run P1_enclose_f1 0 enclose --center $C --out $O/enclose_f1.json
run P2_enclose_f0 0 enclose --profile f0 --out $O/enclose_f0.json
run P3_f1_displace_3e-34 0 enclose --center $C --displace 3e-34
run P3b_f1_displace_1e-12_box_1e-10 0 enclose --center $C --displace 1e-12 --box 1e-10
run P3c_f1_displace_1e-18_box_1e-16 0 enclose --center $C --displace 1e-18 --box 1e-16
run P4_f0_displace_1e-12_box_1e-10 0 enclose --profile f0 --displace 1e-12 --box 1e-10
run P5_f1_rm0.05 0 enclose --center $C --rm 0.05 --rl 0.051 --rr 0.9515 --ntl 300 --ntr 1800
run P6_f1_rm0.06 0 enclose --center $C --rm 0.06 --rl 0.0615 --rr 0.9415 --ntl 450 --ntr 1400
run P7_center_f0 0 center --profile f0 --out $O/centre_f0.json
for m in coef_kap coef_kap_cone coef_w coef_ds coef_centre sign_b pi_over_3 tmap_x gain_x01 enorm_x01 lip_x01 delta_x01 wnorm_x01 vnorm_x01 b_x01 skip_thr eval_outside k_noB k_pointJ k_sign dual_mul; do
  run M_f1_$m 0 enclose --center $C --mutate $m --expect-fail
done
for m in k_pointJ k_sign dual_mul; do
  run M_f1disp_$m 0 enclose --center $C --displace 1e-12 --box 1e-10 --mutate $m --expect-fail
done
for m in coef_kap coef_kap_cone coef_w coef_ds coef_centre sign_b pi_over_3 k_noB k_pointJ k_sign dual_mul; do
  run M_f0_$m 0 enclose --profile f0 --mutate $m --expect-fail
done
for m in k_pointJ k_sign dual_mul; do
  run M_f0disp_$m 0 enclose --profile f0 --displace 1e-12 --box 1e-10 --mutate $m --expect-fail
done
echo DONE >> $O/TABLE.txt
