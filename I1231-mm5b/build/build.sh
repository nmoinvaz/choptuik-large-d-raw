#!/bin/bash
source ~/.cargo/env; cd /Users/nathan/Source/choptuik-main-lift2; source .venv/bin/activate
echo "start $(date -u '+%F %H:%M:%S') UTC commit $(git rev-parse HEAD) host $(hostname)"
export CARGO_INCREMENTAL=0
/usr/bin/time -l bash hp/build.sh
echo "rc $? end $(date -u '+%F %H:%M:%S') UTC"
touch /private/tmp/claude-501/-Users-nathan-Source-choptuik-large-d/106b17c8-6c29-4a77-9d98-4d584d575cf5/scratchpad/b2/mem.log.stop
