#!/bin/bash
for R in 1e-9 1e-10 1e-11 1e-12 1e-14; do echo "rad $R"; /home/nathan/Source/out-360s5/cov5.sh probe --rows=${ROWS:-17} --rad=$R --alts=${ALTS:-6:50}; done
