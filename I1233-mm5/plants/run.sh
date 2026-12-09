#!/bin/bash
# official plants, seeds 11-13 (criteria.md section 5, amended in section 10); one process, nice 19
cd ~/Source/choptuik-i1233 || exit 1
PY=~/venv-md680/bin/python
O=~/Source/choptuik-large-d-raw/I1233-mm5/plants
nice -n 19 $PY -B -I hp/taylor_discs.py plants --out $O --seeds 11 12 13 --plants P1 P2a P2b P2_0 > $O/plants_none.log 2>&1
nice -n 19 $PY -B -I hp/taylor_discs.py plants --out $O --seeds 11 --plants scan > $O/scan.log 2>&1
for m in scramble noweights noloo nohilo nofloor; do
  nice -n 19 $PY -B -I hp/taylor_discs.py plants --out $O --seeds 11 --plants P1 --mutate $m > $O/plants_$m.log 2>&1
done
nice -n 19 $PY -B -I hp/taylor_discs.py report --out $O > $O/report.txt 2>&1
echo done > $O/DONE
