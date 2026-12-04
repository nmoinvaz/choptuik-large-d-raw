#!/bin/bash
# unit: systemd-run --user --unit=i1169luc680 -p MemoryMax=20G -p Nice=15 bash <this>
# the 6.8.0 build against its own reference, at 4 threads (the reference was made at 2)
OUT=$(cd "$(dirname "$0")" && pwd)
cd /home/nathan/Source/choptuik-1169-lu/hp || exit 9
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
date -u '+%F %T UTC start' > "$OUT/lu_compare_md680.log"
git -C /home/nathan/Source/choptuik-1169-lu log --oneline -1 >> "$OUT/lu_compare_md680.log"
/home/nathan/Source/choptuik-1169-bump-venv/bin/python highm_check.py lu --inputs="$OUT/../jets_md680/jets_md680.json" \
  --compare="$OUT/lu_md680.json" --threads=4 >> "$OUT/lu_compare_md680.log" 2>&1
echo "lu_compare_md680 $?" >> "$OUT/exit_codes.txt"
date -u '+%F %T UTC end' >> "$OUT/lu_compare_md680.log"
touch "$OUT/lu_compare_md680.done"
