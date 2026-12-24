#!/bin/bash
wait-arriba unit i360s5-chk16c --timeout 90m
env COVH=1e-16 COVD=s3 /home/nathan/Source/out-360s5/cov5d.sh 115:24:70,65:12:60,45:8:50,36:6:50,27:4:50,0:2:50 rows --only=7,8,9,10,11,12
