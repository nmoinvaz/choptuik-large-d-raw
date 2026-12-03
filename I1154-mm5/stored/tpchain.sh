#!/bin/bash
# amendment 1's D 4000 cases, one after the other: X* (old, new, control), then the real start (new, control)
{
O=/Users/nathan/Source/choptuik-large-d-raw/I1154-mm5/stored
bash $O/tpjob.sh tp_D4000_star --start=$O/start_M8_D4000.json --real=0 --out=$O/tp_D4000_star.json
bash $O/tpjob.sh tp_D4000_real --start=$O/start_M8_D4000.json --old=0 --out=$O/tp_D4000_real.json
exit
}
