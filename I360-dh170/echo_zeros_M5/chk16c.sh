#!/bin/bash
PY=/home/nathan/Source/venv-m937/bin/python
run() { echo "=== $*"; "$@" 2>&1 | cut -c1-300 | tail -${TAILN:-9}; echo "exit ${PIPESTATUS[0]}"; }
run $PY certify_M.py crosscheck 5
run $PY certify_M.py crosscheck 5 --mutate
