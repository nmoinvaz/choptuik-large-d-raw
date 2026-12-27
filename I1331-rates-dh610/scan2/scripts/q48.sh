#!/bin/bash
cd /home/nathan/Source/out-1331rates
wait-arriba log --pattern '^ALLDONE' logs/e20_32.out --timeout 3000
bash m48.sh e20p32 p48
bash m48.sh e20r32 r48
bash m48.sh e20c32 c48
echo Q48DONE
