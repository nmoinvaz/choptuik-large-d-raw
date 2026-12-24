#!/bin/bash
O=/home/nathan/Source/out-360s5
wait-arriba unit i360s5-rowsD --timeout 4h
$O/frameM5.sh 2
$O/frameM5.sh 6
