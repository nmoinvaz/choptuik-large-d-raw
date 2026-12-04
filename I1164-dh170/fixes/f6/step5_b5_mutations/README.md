# fixes/f6/step5_b5_mutations: step 5 stage 1 run of the twelve b5 mutation steps (with b5_bounds) at 82703e10

Machine: dh170-fedora (x86-64 Linux, python-flint 0.9.0, FLINT 3.6.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1164.
Command, from solver/proof of the checkout at 82703e10:
`python3 step5_run.py 1 --commit=82703e10 --work=<dir> --raw=<this folder> --py=<python> --jobs=2 --only=<the twelve b5_mut_* ids> --with-deps`.
`exits.tsv`: all 13 steps (the twelve and b5_bounds) exit 0, as expected.
`cmp_with_b5_mutations_log.py <this folder> solver/proof/b5_mutations.log`: the 12 blocks rebuilt from `step_logs/` equal the stored
`b5_mutations.log` apart from run times (0 of 12 differ); with lines of the stored log changed it exits 1.
`control/`: a planted fault in one mutation (disabled) makes its step exit 3 instead of 0.
