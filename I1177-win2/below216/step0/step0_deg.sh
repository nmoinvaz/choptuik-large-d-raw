#!/bin/bash
# #1177 below D 216, step 0 (plan_below216.md section 8): the guess and the jump of six cases, 4 threads, STOP_AFTER=jump
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
I=C:/Users/nathan/Source/i1177-run/inputs_m32
RUN=/c/Users/nathan/Source/i1177-run/run_point_deg.sh
export STOP_AFTER=jump
run() {  # name D deg sources
  echo "$(date -u +%H:%M:%S) $1 start"
  SRC=$4 DEG=$3 bash $RUN $2 4 $1
  echo "$(date -u +%H:%M:%S) $1 rc $?"
}
run step0_P3_deg2 216.13125 2 $I/release_ls_h13_D228.1312.npz,$I/release_ls_h13_D245.6366.npz,$I/D250_h31.npz
run step0_P3_deg3 216.13125 3 $I/release_ls_h13_D228.1312.npz,$I/release_ls_h13_D245.6366.npz,$I/D250_h31.npz,$I/release_ls_h13_D253.0682.npz
run step0_P3_deg3_shift 216.13125 3 $I/release_ls_h13_D228.1312.npz,$I/release_ls_h13_D245.6366.npz,$I/D250_h31_shift1e-7.npz,$I/release_ls_h13_D253.0682.npz
run step0_P2_deg2 228.13125 2 $I/release_ls_h13_D245.6366.npz,$I/D250_h31.npz,$I/release_ls_h13_D253.0682.npz
run step0_P2_deg3 228.13125 3 $I/release_ls_h13_D245.6366.npz,$I/D250_h31.npz,$I/release_ls_h13_D253.0682.npz,$I/release_ls_h13_D255.0550.npz
run step0_P2_deg3_shift 228.13125 3 $I/release_ls_h13_D245.6366.npz,$I/D250_h31_shift1e-7.npz,$I/release_ls_h13_D253.0682.npz,$I/release_ls_h13_D255.0550.npz
echo "$(date -u +%H:%M:%S) step 0 done"
