#!/bin/bash
# locate must exit 1 and say NOT LOCATED when the iterations run out, and 0 from the stored zero
source /Users/nathan/Source/out-1326y/run/env.sh
J=-9.021947351408703e-21,3.761143810472321e-21,1.0781095328709702e-20,-2.2538125534629475e-20
T locate --start=5.003616197,1.403651465 --from=/Users/nathan/Source/out-1326y/count/r3_pts/p5.000000_1.406250_1.json --dir=/Users/nathan/Source/out-1326y/s1/loc/at --J=$J --iters=2 $N3; echo "at the zero: exit $?"
T locate --start=5.02,1.41 --from=/Users/nathan/Source/out-1326y/count/r3_pts/p5.000000_1.406250_1.json --dir=/Users/nathan/Source/out-1326y/s1/loc/off --J=$J --iters=1 $N3; echo "off the zero, one iteration: exit $?"
