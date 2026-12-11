#!/bin/bash
# R2/R4: the verdict-flip controls (controls2/CRITERIA.md B) on today's table; 4 at a time.
T=~/out1201b/tables/delta_table_added.csv; RC=~/out1201b/R4/added/real_C.json; PY=~/venv/bin/python
printf '%s\n' "P 1" "finite 1" "P 2" "finite 2" "P 3" "finite 3" | xargs -P 4 -L 1 bash -c 'bash ~/w1201b/solver/lowd_law/run_control.sh '"$T $RC"' ~/out1201b/R5/B_$0_s$1 $0 $1 '"$PY"' > ~/out1201b/R5/B_$0_s$1.log 2>&1; echo "B_$0_s$1 exit $?" >> ~/out1201b/R5/exit_codes.txt'
echo done > ~/out1201b/R5/DONE
