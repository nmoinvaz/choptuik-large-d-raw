#!/bin/bash
# box 2 at M = 5 and xi1 0.10, seeded from its own tunes at 0.12
. /d/choptuik-gapcount-out/env.sh
cd $SRC
$PY $OUT/m5seeded.py
