#!/bin/sh
# re-solve of the tuned M5-place point at 320 bits and local tolerance 1e-36
exec env A=3.4473057648190735 W=0.23084043623509043 sh $HOME/Source/out-1326x/bin/tune_x2.sh geo320 \
  $HOME/Source/out-1326x/m7x2/geo4.json --num_rate=4 --prec=320 --num_tol=1e-36
