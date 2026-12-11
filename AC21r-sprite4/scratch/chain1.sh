#!/bin/zsh
while ps -eo cmd | grep -q "[o]ffcentre.sh\|[t]ruth_series2.py 1500 1250 1.0794043933145569197958924373509913688130000000"; do sleep 5; done
./control_alpha.sh
