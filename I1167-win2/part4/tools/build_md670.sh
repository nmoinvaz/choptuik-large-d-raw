#!/bin/bash
# build_md670.sh: venv-md670 = requirements.txt + multidouble's Python package at the 6.7.0 tag's commit (maturin build, Rust)
export PATH="$PATH:/c/Users/nathan/.cargo/bin"
V=/c/Users/nathan/Source/venv-md670
t0=$(date +%s)
$V/Scripts/python.exe -m pip install -q -r /d/choptuik-i1167/requirements.txt pytest 2>&1 | tail -n 3
echo "requirements done $(( $(date +%s)-t0 )) s"
$V/Scripts/python.exe -m pip install -v "multidouble @ git+https://github.com/nmoinvaz/multidouble@6c4ca488ca143209182ce67f74c0678edcaf4c3d#subdirectory=python" > /c/Users/nathan/AppData/Local/Temp/claude/523dfab21076911b/1a0c5d8e-d913-46b1-bc96-29cee8f668ec/scratchpad/md670/pip_multidouble.log 2>&1
echo "multidouble pip exit $? after $(( $(date +%s)-t0 )) s"
