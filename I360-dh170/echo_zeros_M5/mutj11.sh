#!/bin/bash
. /home/nathan/Source/out-360s5/env.sh
export COVH=1e-16 COVD=s3
date -u
/home/nathan/Source/out-360s5/cov5d.sh 115:24:70,65:12:60,45:8:50,36:6:50,27:4:50,0:2:50 mutate --j=11; echo "mutate rc $?"
date -u
