#!/usr/bin/env bash
# Run B: the command on the branch (cad12fd7), with and without --plant=1e-9.
D=$(cd "$(dirname "$0")" && pwd)
"$D/run_cvs.sh" "$HOME/Source/choptuik-1165chain" "$D/runB" plain
"$D/run_cvs.sh" "$HOME/Source/choptuik-1165chain" "$D/runB" plant 1e-9
