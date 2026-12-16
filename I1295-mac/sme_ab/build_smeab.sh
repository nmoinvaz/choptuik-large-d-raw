#!/bin/bash
# build_smeab.sh : t5's m411. hp at 55e8acb2 (venv-1294's commit) built on multidouble 10.3.0 plus md_smeenv.patch, which
# reads the cap of SME's D-products from MD_SME_DMAT_USERS (0: none by SME), into a new venv beside the running lanes.
# Touches no running job's venv or checkout. DRY=1 prints the paths and stops.
S=$HOME/Source; W=$S/choptuik-smeab; V=$S/venv-smeab; M=$S/md-smeenv; O=$S/raw-1274/I1295-mm5/sme_ab
C=55e8acb2e8506dc50fb3cba836d447a431c90599; T=d49da95ecd993ec4ff231917f14b2b96d2843234
stamp() { echo "$(date -u '+%F %T') $1"; }
echo "W $W V $V M $M O $O"
[ -n "$DRY" ] && exit 0
for p in "$W" "$V" "$M"; do [ -e "$p" ] && { echo "exists: $p"; exit 90; }; done
[ -f "$O/md_smeenv.patch" ] || { echo "no $O/md_smeenv.patch"; exit 90; }
source "$HOME/.cargo/env"
unset HP_FFT_DMAT HP_COMPACT_DMAT MD_SME_DMAT_USERS
stamp "worktree"
git -C "$S/choptuik-i1294" worktree add --detach "$W" "$C" || exit 91
stamp "multidouble 10.3.0"
git clone -q --depth 1 --branch 10.3.0 https://github.com/nmoinvaz/multidouble.git "$M" || exit 92
[ "$(git -C "$M" rev-parse HEAD)" = "$T" ] || { echo "tag 10.3.0 is not $T"; exit 93; }
git -C "$M" apply "$O/md_smeenv.patch" || exit 94
git -C "$M" diff --stat
printf '\n[patch.crates-io]\nmultidouble = { path = "%s" }\n' "$M" >> "$W/hp/Cargo.toml"
cd "$W" || exit 95
stamp "venv start"
uv venv --seed --python 3.14 "$V" || exit 96
uv pip install --python "$V/bin/python" -r requirements.txt || exit 97
PIP_NO_CACHE_DIR=1 "$V/bin/python" -m pip uninstall -y multidouble
echo "pip uninstall rc $?"
stamp "venv end"
export VIRTUAL_ENV="$V" PATH="$V/bin:$PATH"
export CARGO_PROFILE_RELEASE_STRIP=false CARGO_BUILD_JOBS=4 CARGO_INCREMENTAL=0
stamp "build start"
/usr/bin/time -l -o "$O/time_build.txt" nice -n 10 bash hp/build.sh > "$O/build.log" 2>&1
RC=$?
stamp "build end rc $RC"
[ $RC -eq 0 ] || exit 98
# the lock takes multidouble 10.3.0 from the patched path, not from crates.io
awk '/^name = "multidouble"$/{f=1} f&&/^$/{exit} f' hp/Cargo.lock | tee "$O/lock_multidouble.txt"
if grep -q '^version = "10.3.0"$' "$O/lock_multidouble.txt" && ! grep -q '^source' "$O/lock_multidouble.txt"; then
  echo "OK   lock: multidouble 10.3.0 from the path"
else
  echo "BAD  lock"; exit 99
fi
# the patch's text is in the new module and not in venv-1294's (the control)
so() { find "$1/lib" -name '_hpkernel*.so' | head -1; }
N=$(so "$V"); B=$(so "$S/venv-1294")
echo "new $N"; echo "base $B"
grep -aq MD_SME_DMAT_USERS "$N" && echo "OK   patch in the new module" || { echo "BAD  patch not in the new module"; exit 99; }
grep -aq MD_SME_DMAT_USERS "$B" && { echo "BAD  control: venv-1294's module has the patch's text"; exit 99; } || echo "OK   control: venv-1294's module lacks it"
stamp "build checks pass"
