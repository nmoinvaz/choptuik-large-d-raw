#!/bin/bash
# step 0 at D 1000: A at xi1 0.10 and B at 0.2, then the radius control C (plain Newton at 0.2 from the stored start)
{
O=/Users/nathan/Source/choptuik-large-d-raw/I1154-mm5/stored
bash $O/job.sh b2n_D1000 --start=$O/start_M8_D1000.json --xi1=0.10 --polish=0.2 --out=$O/b2n_D1000.json
bash $O/job.sh b2n_C_D1000 --start=$O/start_M8_D1000.json --xi1=0.2 --maxeval=8 --out=$O/b2n_C_D1000.json
exit
}
