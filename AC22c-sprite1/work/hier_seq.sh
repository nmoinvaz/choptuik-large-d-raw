#!/bin/bash
echo $$ > ~/outac22c/pids/hier_seq.pid
~/outac22c/work/run_hier.sh hierB2 16 900 900 96 0.4
~/outac22c/work/run_hier.sh hierC2 16 1000 1000 64 0.5
~/outac22c/work/run_hier.sh hierA2 14 900 900 64 0.5
