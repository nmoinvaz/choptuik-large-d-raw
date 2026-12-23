#!/bin/bash
for L in "$@"; do
  ~/out364x/scan_L0.sh $L > ~/out364x/scan$L.log 2>&1
  ~/out364x/scan_close.sh $L > ~/out364x/scanclose$L.log 2>&1
done
