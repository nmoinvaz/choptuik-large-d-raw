set -eo pipefail
cat > solver/proof/zz_planted_la_site.py <<'PY'
import numpy as np


def planted(a):
    return np.linalg.inv(a)
PY
set +e; python solver/proof/check_la_sites.py > "$RUNNER_TEMP/planted.out"; rc=$?; set -e
mv solver/proof/zz_planted_la_site.py "$RUNNER_TEMP/"
cat "$RUNNER_TEMP/planted.out"
test $rc -eq 1
grep -q "SITE LEFT: zz_planted_la_site.py" "$RUNNER_TEMP/planted.out"
