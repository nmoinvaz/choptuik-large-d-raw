#!/bin/bash
# OUT=<dir> ROOT=<checkout> site_run.sh <tag> <arm 0|1> <dir under ROOT> <script> [args...]: one run of a site script in
# venv-gmpy2, arm 0 with gmpy2 as mpmath's backend, arm 1 with MPMATH_NOGMPY=1, under nice 10 with at most 4 BLAS
# threads. Outputs in $OUT/sites/<tag>_<arm>.{out,err,rc,backend,time,files}: .files holds every file the run wrote
# in the checkout (copied, then the checkout is restored: tracked files checked out again, new files moved there), and
# .files.txt lists them with "same" or "differs" against the committed file.
S=${OUT:?set OUT}
R=${ROOT:?set ROOT}
PY=/Users/nathan/Source/venv-gmpy2/bin/python
tag=$1; arm=$2; dir=$3; shift 3
b="$S/sites/${tag}_$arm"
mkdir -p "$S/sites"
if [ -n "$(git -C "$R" status --porcelain --untracked-files=all)" ]; then
  echo "checkout not clean before $tag $arm" >&2; git -C "$R" status --porcelain --untracked-files=all >&2; exit 9
fi
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4 MKL_NUM_THREADS=4
echo running > "$b.rc"
cd "$R/$dir" || exit 9
{ date -u '+start %Y-%m-%d %H:%M:%S'; uptime; echo "cwd $dir"; echo "cmd $*"; } > "$b.time"
if [ "$arm" = 1 ]; then
  MPMATH_NOGMPY=1 "$PY" -c "import mpmath.libmp as l; print(l.BACKEND)" > "$b.backend"
  MPMATH_NOGMPY=1 nice -n 10 /usr/bin/time -l "$PY" "$@" > "$b.out" 2> "$b.err"
else
  env -u MPMATH_NOGMPY "$PY" -c "import mpmath.libmp as l; print(l.BACKEND)" > "$b.backend"
  env -u MPMATH_NOGMPY nice -n 10 /usr/bin/time -l "$PY" "$@" > "$b.out" 2> "$b.err"
fi
rc=$?
echo "$rc" > "$b.rc"
date -u '+end %Y-%m-%d %H:%M:%S' >> "$b.time"
: > "$b.files.txt"
git -C "$R" status --porcelain --untracked-files=all | while IFS= read -r line; do
  st=${line:0:2}; p=${line:3}
  mkdir -p "$b.files/$(dirname "$p")"
  if [ "$st" = "??" ]; then
    mv "$R/$p" "$b.files/$p"
    echo "new $p" >> "$b.files.txt"
  else
    cp -p "$R/$p" "$b.files/$p"
    if git -C "$R" diff --quiet -- "$p"; then echo "same $p" >> "$b.files.txt"; else echo "differs $p" >> "$b.files.txt"; fi
    git -C "$R" checkout -q -- "$p"
  fi
done
exit "$rc"
