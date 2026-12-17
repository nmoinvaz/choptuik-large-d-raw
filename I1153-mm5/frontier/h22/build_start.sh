#!/bin/bash
# build_start.sh (shim, t5 m445): the lanes call this path; it runs build_start_m445.sh with the same arguments. The old script is build_start_pre_m445.sh.
exec bash "$(dirname "$0")/build_start_m445.sh" "$@"
