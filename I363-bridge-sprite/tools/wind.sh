#!/bin/bash
# usage: wind.sh TAG GAPFILE [extra args]
J=~/out363t/jfinal; R=~/raw363u/I363-bridge-sprite; tag=$1; gap=$2; shift 2
nice -n 10 ~/venv/bin/python complex_amp_winding.py path $J/sector_R12_K16_8.jsonl:sort $J/sector_R12_K16_9.jsonl:sort $J/sector_R12_K16_10.jsonl:sort $J/sector_R12_K16_11.jsonl:sort $J/sector_R12_K16_12.jsonl:sort $gap:sort $J/sector_R12_K16_13.jsonl:off:rev $J/sector_R12_K16_14.jsonl:sort $J/sector_R12_K16_15.jsonl:sort "$@" > $R/winding/$tag.log 2>&1
echo "$tag exit $?"; tail -n 4 $R/winding/$tag.log | cut -c1-300
