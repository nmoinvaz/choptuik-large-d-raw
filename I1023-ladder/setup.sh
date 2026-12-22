set -e
C=67f540f862ab496fb957ee0f53109f418efb55c5
cd ~/choptuik-large-d && git fetch -q origin wip/i1023-gridcount && { [ -e ~/w1023 ] || git worktree add -q --detach ~/w1023 $C; }
[ -e ~/raw1023 ] || git clone -q --filter=blob:none --no-checkout --depth 1 https://github.com/nmoinvaz/choptuik-large-d-raw ~/raw1023
cd ~/raw1023 && git sparse-checkout set --no-cone '/I951-win/solves/k0c_D40_mutnorows_D40.0201_32x121.npz' '/I1023-mac/grids/states/U0_101.npz' '/I1023-mac/grids/states/U0_141.npz' && git checkout -q
git log --oneline -1 | cut -c1-60; sha256sum I951-win/solves/*.npz I1023-mac/grids/states/*.npz | cut -c1-90
~/venv/bin/python -c "import scipy,mpmath,flint,multidouble,numpy; print('scipy',scipy.__version__)" || VIRTUAL_ENV=~/venv uv pip install -q scipy
~/venv/bin/python -c "import scipy; print('scipy',scipy.__version__)"
git -C ~/w1023 log --oneline -1; free -g | sed -n 2p; cut -d' ' -f1-3 /proc/loadavg
