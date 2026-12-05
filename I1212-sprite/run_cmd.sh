#!/bin/bash
# usage: run_cmd.sh ID DIR CMD...   runs CMD in DIR under nice, 600 s limit; log to logs/ID.log
id="$1"; dir="$2"; shift 2
log="$HOME/out1212/logs/$id.log"
{
  echo "# id: $id"
  echo "# dir: $dir"
  echo "# cmd: $*"
  echo "# start: $(date -u '+%Y-%m-%d %H:%M')"
} > "$log"
( cd "$dir" && nice -n 10 timeout 600 "$@" ) >> "$log" 2>&1
rc=$?
echo "EXIT $rc" >> "$log"
echo "# end: $(date -u '+%Y-%m-%d %H:%M')" >> "$log"
echo "$id EXIT $rc"
