#!/bin/bash
# Waits until ddet_r2.exit and ddet_chord.exit exist (their 4 threads are free), then starts the two hybrid evaluations at 0.122 detached.
HERE=$(cd "$(dirname "$0")" && pwd)
RAW=$(cd "$HERE/.." && pwd)
IN=$RAW/I1101-dh170/in
until [ -f "$HERE/ddet_r2.exit" ] && [ -f "$HERE/ddet_chord.exit" ]; do sleep 20; done
echo "$(date -u '+%Y-%m-%d %H:%M:%S UTC') dd runs r2 and chord ended; starting the hybrid evaluations"
python3 "$HERE/common/launch_1070.py" "$HERE/hyb_r2.out" -- "$HERE/run_hyb.sh" hyb_r2 "$IN/l1kc127k035w2.jsonl" "$IN/sol_l1kc127k035w2_D23.0000.npy" --pin=25ba3a91,9111bfca
python3 "$HERE/common/launch_1070.py" "$HERE/hyb_chord.out" -- "$HERE/run_hyb.sh" hyb_chord "$IN/l1kc127k035w2.jsonl" "$RAW/I1110-macm3/sol_chord035_D23.0000.npy" --pin=205b6a90,9111bfca
