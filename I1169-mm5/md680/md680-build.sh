#!/bin/bash
{
set -u
exec > $HOME/Source/md680-build.log 2>&1
date -u '+start %F %T UTC'
W=$HOME/Source/choptuik-md680
cd $HOME/Source/choptuik-large-d || exit 1
git fetch -q origin || exit 1
[ -e $W ] || git worktree add --detach $W origin/bump/multidouble-6.8 || exit 1
cd $W && git log --oneline -1
command -v uv maturin
[ -e $HOME/venv-md680 ] || uv venv --seed -p 3.14 $HOME/venv-md680 || exit 1
source $HOME/venv-md680/bin/activate
uv pip install -q -r requirements.txt maturin || exit 1
PIP_NO_CACHE_DIR=1 python -m pip uninstall -y multidouble
export CARGO_PROFILE_RELEASE_STRIP=false
/usr/bin/time -l bash hp/build.sh; echo "build rc $?"
python -c "import hpkernel, importlib.metadata as m; print(hpkernel.__file__); print(m.distribution('multidouble').read_text('direct_url.json'))"
date -u '+md680 build done %F %T UTC'
exit
}
