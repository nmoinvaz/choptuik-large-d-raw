# fixes/f5/step5_b5_path: step 5 stage 1 run of b5_path, with its dependency b5_bounds, at 827f12ad

Machine: dh170-fedora (x86-64 Linux, python-flint 0.9.0, FLINT 3.6.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1164.
Command, from solver/proof of the checkout at 827f12ad:
`python3 step5_run.py 1 --commit=827f12ad --work=<dir> --raw=<this folder> --py=<python> --jobs=1 --only=b5_path --with-deps`.
`exits.tsv`: b5_bounds 0 and b5_path 0, both as expected (5 s for b5_path).
The regenerated `b5_bounds_k0.3_Z0.0085.json` equals the stored file except its `time` field (0.455 s against 1.067 s).
`step_logs/b5_path.log` equals the stored `b5_path_n1e8.log` apart from its first line (the command) and the appended `exit 0`.
