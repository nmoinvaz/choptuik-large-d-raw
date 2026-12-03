# I349-dh610: clean-room rerun of the commands README.md quotes, by README section (#349), part by part

Machine: dh610 (dh610-fedora, i7-12700), one process at nice 10, no builds. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/349.
Tool: `reproduce_readme.py` of `origin/wip/i349-reproduction` (5c40fcff, dh170's pass of 2026-11-22, not on main), copied untracked beside the README it reads.
Clone: fresh `git clone` of main at 5617cb05; venv as SETUP.md says (uv, Python 3.14.10, `requirements.txt`: numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0,
sympy 1.14.0, python-flint 0.9.0 with FLINT 3.6.0, maturin 1.16.0); every SETUP.md step up to `pip install .` ran and exited 0 (`setup.log`).

## Written before the runs

Part 0, the controls (`--control`, fast rows): a planted number in a scratch README flags its row and no other, a planted command its row as STALE,
a command that exits 1 and a missing named file flag theirs (dh170's control passed the same way). `--links` and `--coverage` run on the real README.
Part 1, Main results (README lines 85 to 189), predicted from the dh170 pass of the same section:
- `largeD_formal_check`, `largeD_transport_sympy`, `heat_form`, `fast_eigenvalues`: run, exit 0, no number quoted: OK, in about 39 s, 18 s, 2 s and
  (dh170's time for `fast_eigenvalues`), within a factor 2.
- `fixed_point`, `fixed_point_M`, `validated_int`, `krawczyk`: NOT RUN as named code with no quoted invocation or number, as before.
A different verdict is a change since 2026-11-22 and is reported with its cause if one is known.
