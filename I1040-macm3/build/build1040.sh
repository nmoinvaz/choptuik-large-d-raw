#!/bin/zsh
# venv and hpkernel build for #1040 on macm3
set -eu
cd ~/Source/t5-1040
date -u '+start %Y-%m-%d %H:%M:%S'
[ -d ~/Source/venv-1040 ] || python3.14 -m venv ~/Source/venv-1040
source ~/Source/venv-1040/bin/activate
python -m pip install -q --upgrade pip
python -m pip install -q maturin numpy
PIP_NO_CACHE_DIR=1 python -m pip uninstall -y multidouble || true
export CARGO_PROFILE_RELEASE_STRIP=false
nice -n 10 bash hp/build.sh
python -c "import importlib.metadata as m; print(m.distribution('multidouble').read_text('direct_url.json'))"
date -u '+end %Y-%m-%d %H:%M:%S'
