#!/bin/bash
# runs build_air_c2.sh once, then removes its own launchd job so launchd does not restart it
R=$HOME/Source/i1119
bash $R/build_air_c2.sh
launchctl remove com.i1119.build_c2
