#!/bin/bash
# Shim: chain 4 (run_h22d.sh, running) calls this file by name; the stage runs the e version, with main 4348563d's pilot, which logs
# junk_edge_sigma (t5's hc of 14 Dec 2026). The c version is run_h22_s3c_walk_orig.sh. PTS, EDGE, DRY and Z1FAIL pass through.
exec bash "$HOME/Source/choptuik-large-d-raw/I1153-dh610/nh/h22/run_h22_s3e_walk.sh" "$@"
