#!/usr/bin/env bash
# Control A: the command at 07490fbf, with and without --plant=1e-9, one after the other.
D=$(cd "$(dirname "$0")" && pwd)
"$D/run_cvs.sh" "$HOME/Source/choptuik-1165c07" "$D/controlA" plain
"$D/run_cvs.sh" "$HOME/Source/choptuik-1165c07" "$D/controlA" plant 1e-9
