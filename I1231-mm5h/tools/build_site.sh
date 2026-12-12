#!/bin/bash
# Build hp's release kernel of a worktree into its own site folder (not a venv):  build_site.sh WORKTREE SITE
# The folder holds hpkernel and the multidouble Python package at the commit the worktree's pyproject names; run with
# PYTHONPATH=SITE (not python -I). Native build as hp/build.sh does.
set -euo pipefail
WT=$1; SITE=$2
PYV=$HOME/Source/choptuik-i1231r5/.venv
cd "$WT/hp"
rm -rf dist
RUSTFLAGS="-C target-cpu=native" nice -n 2 /usr/bin/time -l "$PYV/bin/maturin" build --profile release -i "$PYV/bin/python" --out dist
mkdir -p "$SITE"
uv pip install --python "$PYV/bin/python" --target "$SITE" --no-deps --reinstall dist/hpkernel-0.1.0-cp314-*.whl
MD=$(sed -n 's/.*"\(multidouble @ [^"]*\)".*/\1/p' pyproject.toml)
uv pip install --python "$PYV/bin/python" --target "$SITE" --no-deps --reinstall "$MD"
PYTHONPATH="$SITE" "$PYV/bin/python" -c "import hpkernel, multidouble; print('site ok', hpkernel.__file__, hpkernel.isa(), multidouble.isa())"
