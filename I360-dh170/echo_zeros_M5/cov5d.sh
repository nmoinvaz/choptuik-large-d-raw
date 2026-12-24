#!/bin/bash
# cov5d.sh DISCS CMD [args]: cov5.sh with --discs=DISCS, run directory $COVD
D=$1; shift
exec /home/nathan/Source/out-360s5/cov5.sh "$1" --discs=$D "${@:2}"
