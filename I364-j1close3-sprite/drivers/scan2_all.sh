#!/bin/bash
for L in "$@"; do ~/out364x/scan2_L0.sh $L > ~/out364x/scan2_$L.log 2>&1; done
