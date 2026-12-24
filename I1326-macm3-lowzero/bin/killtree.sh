#!/bin/bash
# end a process of mine and its descendants
for c in $(pgrep -P "$1"); do "$0" "$c"; done
kill "$1" 2>/dev/null
