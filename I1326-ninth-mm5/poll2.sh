cd ~/Source/out-1326n9; for f in cl9b acc9b acc5 jt25b up9b up6; do echo "== $f"; grep -E "npz|exit|Error|Trace|stopped|DONE" $f.log | tail -5|cut -c1-200; done; date -u
