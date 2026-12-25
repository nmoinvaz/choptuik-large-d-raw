#!/bin/zsh
# rerun the rows of the table made before the chained reader, 3 at a time
O=/Users/nathan/Source/out-1326gl
cd /Users/nathan/Source/choptuik-1326gl/choptuik-large-d/hp
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
/Users/nathan/Source/venv-1274/bin/python - > $O/rerun/list.txt <<'PY'
import csv
O = "/Users/nathan/Source/out-1326gl/"
rows = {r["state"]: r for f in ("first_run.csv", "side.csv") for r in csv.DictReader(open(O + f))}
for k, (p, r) in enumerate(sorted(rows.items(), key=lambda i: -int(i[1]["M"]))):
    print(k, r["solution"], p)
PY
caffeinate -is xargs -n 3 -P 3 zsh -c 'nice -n 10 /Users/nathan/Source/venv-1274/bin/python ingoing_ray.py state /Users/nathan/Source/out-1326gl/rawtree/$2 --name=$1 --src=$2 --csv=/Users/nathan/Source/out-1326gl/rerun/$0.csv > /Users/nathan/Source/out-1326gl/rerun/$0.log 2>&1; echo "exit $?" >> /Users/nathan/Source/out-1326gl/rerun/$0.log' < $O/rerun/list.txt
date -u '+done %Y-%m-%d %H:%M' > $O/rerun/done
