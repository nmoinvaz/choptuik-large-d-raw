cd ~/Source/out-1326n9; for f in down9 down6 r9_200b hi9a hi5 cl9b up5; do echo "== $f"; grep -E "npz|step [+-]|exit|Error|stopped|homog|DONE" $f.log | tail -5|cut -c1-190; done; date -u
