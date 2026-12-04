#!/usr/bin/env bash
# Plant control: --plant=1.1e-9 on the branch, to be compared with the stored 1.0e-9 plant file (must fail B5).
D=$(cd "$(dirname "$0")" && pwd)
"$D/run_cvs.sh" "$HOME/Source/choptuik-1165chain" "$D/runB" plant11 1.1e-9
