#!/bin/bash
# OUT=<dir> ROOT=<checkout> pair.sh <tag> <dir under ROOT> <script> [args...]: arm 0 (gmpy2), then arm 1 (MPMATH_NOGMPY=1),
# then compare_sites.py on the two; the comparison goes to $OUT/sites/<tag>.cmp
H=$(cd "$(dirname "$0")" && pwd)
tag=$1
"$H/site_run.sh" "$tag" 0 "${@:2}"; r0=$?
"$H/site_run.sh" "$tag" 1 "${@:2}"; r1=$?
/Users/nathan/Source/venv-gmpy2/bin/python "$H/compare_sites.py" "$OUT/sites" "${tag}_0" "${tag}_1" --root="$ROOT" > "$OUT/sites/$tag.cmp"
c=$?
echo "$tag: exit $r0 / $r1, $(tail -1 "$OUT/sites/$tag.cmp")"
exit $c
