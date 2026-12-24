# I364-b3chain-sprite: Theorem B(3) at u* = 0.00855 run as one chain (b3_chain.sh)

Machine: Fly sprite choptuik-sprite4, x86-64 Linux, 4 processes. python-flint 0.9.0.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/364

- `run/`: the records every link wrote. `logs/`: one log per link and control. `done.txt`: exit codes and times.
- `check_today.txt`: b3_chain_check.py on the stored records of the day.
- Written by `bash b3_chain.sh OUT RAW` (solver/proof). A second run from the merge branch gave the same 161 records apart from times.
