#!/bin/bash
{
cd /Users/nathan/Source/choptuik-1108/hp || exit 1
echo "start $(date -u '+%H:%M:%S')"
timeout 1800 nice -n 10 /Users/nathan/venv-314/bin/python3 ladder_fit.py planted --ladders=X --D=250.0,300.0,360.0,432.0,519.0,622.0,747.0,896.0,1000.0,1291.0,1549.0,2000.0,2231.0,2828.0,3214.0,4000.0,4628.0,5555.0,6666.0,8000.0 --rel=2.1,1.7,1.7,1.3,0.91,1.6,0.73,0.68,0.47,0.78,0.66,0.65,0.66,0.65,1.3,0.64,1.5,0.63,0.64,0.7 --sigmas=1e-25 --seeds=2 --vars=w --truths=P@0.055 --out=/private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/ed596cfd-0363-47a1-902d-c970fa6a2ef5/scratchpad/i1108run/pilot_w.json > /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/ed596cfd-0363-47a1-902d-c970fa6a2ef5/scratchpad/i1108run/pilot_w.log 2>&1
echo "pilot rc $? $(date -u '+%H:%M:%S')"
exit
}
