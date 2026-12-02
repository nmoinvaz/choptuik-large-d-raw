#!/bin/bash
# Fetch the 18 states that run_all.sh reads into states/ (slashes of the raw path replaced by _), from a clone of
# the raw-data repository, and check them against states.sha256.  Usage: bash fetch_states.sh RAW_CLONE [REV]
{
set -eu
RAW=$1
REV=${2:-origin/main}
cd "$(dirname "$0")"
mkdir -p states
for p in I945-win2/leg/states/lowD343_D3.043150_M384.npz I945-win2/leg/states/lowD343_D3.043150_M320.npz \
         T39-win/hp/data/lowD_states/lowDvh_D3.5000_M128.npz T35-win/hp/data/lowD_states/lowDvh_D3.5000_M80.npz \
         T45-win/hp/data/lowD_states/d4hm15_D4.0000_M192.npz T45-win/hp/data/lowD_states/d4hm15_D4.0000_M128.npz \
         T79-win/m64_D5.0000.npz T79-win/down_D5.0000.npz T79-win/m64_D8.0000.npz T79-win/down_D8.0000.npz \
         I254-mac/states/up2_D20.0437_M48.npz I1088-mac-a/form_s/states/s_D20.0437.npz \
         I254-mac/states/up7_D40.0201_M48_kf13.npz T138-win2/chain/anm_pin3_D85.0000.npz \
         I1098-mac-a/ladder_records/D250/release_ls_h31_D250.0000.npz I1088-mac-a/form_s/j250_held/jump_s_D250.0000.npz \
         I1098-mac-a/ladder_records/D1000/release_ls_h31_D1000.0000.npz \
         I1098-dh610/budget1000/base/release_ls_h13_D1000.0000.npz; do
  git -C "$RAW" show "$REV:$p" > "states/${p//\//_}"
done
shasum -a 256 -c states.sha256
exit
}
