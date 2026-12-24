#!/bin/bash
O=/home/nathan/Source/out-360s5
wait-arriba unit i360s5-h3c24 --timeout 120m
$O/h1M5.sh
$O/frameM5.sh 1
$O/frameM5.sh 5
