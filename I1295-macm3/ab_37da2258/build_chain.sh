#!/bin/bash
# one build at a time: pre, then post (post only if pre exited 0)
F=$HOME/Source/choptuik-large-d-raw/I1295-macm3/ab_37da2258
bash $F/build_ab.sh pre
if [ "$(cat $F/build_pre.exit 2>/dev/null)" = 0 ]; then bash $F/build_ab.sh post; else echo "pre failed: post not started" > $F/build_chain.out; fi
