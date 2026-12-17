#!/bin/bash
# gate.sh: stops unit chain-h22-1274-d300953125-dh610 by gate.py: Newton step 1 cuts |F| by less than 3, or |F| after step 2 above 1e-26 (before the factor)
F=~/Source/raw-1274/I1274-dh610/d300953125_m320_h22
exec python3 -I $F/gate.py $F/run.log chain-h22-1274-d300953125-dh610
