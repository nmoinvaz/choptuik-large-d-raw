#!/bin/bash
# One step of the queue in inputs/list.txt. Usage: run_step.sh "<LIFT_ARGS or empty>"; the unit that runs it carries the stop rules.
export PY=$HOME/Source/venv-1231c/bin/python HP=$HOME/Source/choptuik-1231c/hp LANES=1 THREADS=6 HOURS=14
export LIFT_ARGS="${1:-}"
cd $HOME/Source/choptuik-large-d-raw/I1231-dh170c
if [ ! -s kernel.txt ]; then
  $PY -c "import hpkernel; print('hpkernel', hpkernel.__file__)" > kernel.txt 2>&1
  git -C $HP rev-parse HEAD >> kernel.txt
fi
bash tools/lowd_lift.sh $HOME/Source/choptuik-large-d-raw I1231-dh170c
echo "rc $? $(date -u '+%F %T')" >> step.exit
