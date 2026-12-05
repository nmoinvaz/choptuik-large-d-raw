# #1177 below D 216: tools_deg/ladder_new.sh less its three edits is the pinned ladder_new.sh (blob 3039e5b9); run_point_deg.sh checks the hash
import sys

s = open(sys.argv[1], encoding='utf-8', newline='').read()
stop = '[ "${STOP_AFTER:-}" = jump ] && exit 0      # the degree test (#1177 below D 216): the guess and the jump only\n'
tries = ('export KSGATE_EXTRA="--down 1 --step 100 --ks0 $KS0 --tries ${TRIES:-6}"      # the gate steps up at most TRIES times '
         "(ks_gate.py's default 6 ends at ks0 + 600 + 100: D 196 needs more)\n")
orig = 'export KSGATE_EXTRA="--down 1 --step 100 --ks0 $KS0"\n'
assert s.count("--deg ${DEG:-2}") == 1 and s.count(stop) == 1 and s.count(tries) == 1
open(sys.argv[2], 'w', encoding='utf-8', newline='').write(s.replace("--deg ${DEG:-2}", "--deg 2").replace(stop, "").replace(tries, orig))
