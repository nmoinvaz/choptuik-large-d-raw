#!/bin/bash
# runs air_a3.txt once through profair.sh, then removes its own launchd job so launchd does not restart it
R=$HOME/Source/i1119
bash $R/profair.sh $R/air_a3.txt
launchctl remove com.i1119.prof_a3
