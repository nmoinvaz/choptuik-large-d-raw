#!/bin/bash
{
S=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/93c46acf-12fa-4cec-bdfa-fe7074d92047/scratchpad
P=$S/raw1129/I1129-mac/planted
cd $P || exit 1
export PYTHONPATH=$S/site1129b
for i in $(seq 1 40); do grep -q 'kcol rc .* (rc 0 means' runs_b.txt && break; sleep 15; done
nice -n 15 /Users/nathan/venv-314/bin/python jtime.py start/D1000_zJ0.5.npz --ksf=1517 --kfreeze=13 --parts=2 > basin/jtime_D1000_ks1517.log 2>&1
echo "jtime_D1000_ks1517 rc $? $(date -u '+%Y-%m-%d %H:%M')" >> runs_b.txt
exit 0
}
