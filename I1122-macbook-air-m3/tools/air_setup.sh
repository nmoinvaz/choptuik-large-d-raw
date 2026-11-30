#!/bin/bash
# air_setup.sh: macbook-air-m3 setup for #1122: clone, three hp worktrees (baseline d40a9c62, A, B), venv, states.
{
R=$HOME/Source/i1122
mkdir -p $R/rawx
export PATH=$HOME/.cargo/bin:$PATH
cd $R
exec > $R/setup.log 2>&1
date -u '+start %F %H:%M:%S UTC'; hostname; sysctl -n machdep.cpu.brand_string hw.memsize
rustup toolchain install 1.100.0 --profile minimal || { echo "rustup failed"; exit 1; }
RUSTUP_TOOLCHAIN=1.100.0 rustc -V
[ -d repo ] || git clone --reference $HOME/Source/choptuik-large-d --branch wip/i1122-inline https://github.com/nmoinvaz/choptuik-large-d.git repo || exit 1
cd repo
git fetch origin wip/i1122-inline
git rev-parse HEAD
for p in "base d40a9c62" "A f91c9c1e" "B a8166a6a"; do
  set -- $p
  [ -d $R/hp_$1 ] || git worktree add --detach $R/hp_$1 $2
  echo "$1 $(git -C $R/hp_$1 rev-parse HEAD)"
  grep -nE '^\[patch|^multidouble = \{ git' $R/hp_$1/hp/Cargo.toml | cut -c1-200
done
cd $R
[ -d venv ] || /opt/homebrew/bin/python3 -m venv venv || exit 1
venv/bin/python --version
venv/bin/pip install -q numpy==2.5.4 scipy==1.18.1 mpmath==1.3.0 sympy==1.14.0 python-flint==0.9.0 maturin==1.16.0 || exit 1
RUSTUP_TOOLCHAIN=1.100.0 venv/bin/pip install -q "multidouble @ git+https://github.com/nmoinvaz/multidouble@8c4360ac0be804d081faeea524e5c1c6e2fffaaa#subdirectory=python" || exit 1
venv/bin/pip list
for f in I1098-mm5/ladder/D20000/start/src/release_ls_h23_D6666.0000.npz I1098-mm5/ladder/D1291/tail/release_ls_h31_D1291.0000.npz \
         I903-win2/ks_chain/leg07_D222.0000_ks240/anm_pin3_D229.0509.npz I608-dh610/restart4_d6/anm_pin3_D253.3382.npz; do
  mkdir -p rawx/$(dirname $f)
  curl -fsSL -o rawx/$f https://raw.githubusercontent.com/nmoinvaz/choptuik-large-d-raw/main/$f || echo "curl failed $f"
  shasum -a 256 rawx/$f
done
date -u '+end %F %H:%M:%S UTC'
echo "setup done"
exit
}
