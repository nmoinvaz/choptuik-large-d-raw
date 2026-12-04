#!/bin/bash
# merge_classify.sh [base]: rebuilds the audit table with this batch's results added, by the audit's own classify.py.
#   1. takes dh370's folder I1158-dh370/audit and the F3 step logs from the raw repository's origin/main (git archive, in the work area),
#   2. adds this batch's results/ and new/ and units_w.py (not with `base`: then the table is dh370's inputs alone, a check that classify.py
#      runs here and what it gives with this checkout's stored files),
#   3. runs `classify.py CHECKOUT F3 > audit.tsv 2> classify.err` there (this port as audit_run.py: the same compare code, the Windows masks),
#   4. writes audit_long_rows.tsv (the 34 rows), audit_changed_rows.txt (rows that differ from dh370's audit.tsv) and the family counts.
# Output in $OUT: audit_new.tsv, classify_new.err, audit_long_rows.tsv, audit_changed_rows.txt.
export PATH="/usr/bin:/bin:/mingw64/bin:$PATH"
export PYTHONUTF8=1 AUDIT_WORK=D:/choptuik-i1158-audit-work AUDIT_CHECKOUT=D:/choptuik-i1158w/solver/proof AUDIT_PY=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
MODE=${1:-full}
L=/d/choptuik-i1098-raw-live/I1158-win2/audit-long
RAW=/d/choptuik-i1157-raw-push
M=/d/choptuik-i1158-audit-work/merge_$MODE
PYW=C:/Users/nathan/Source/venv-main1157/Scripts/python.exe
cd $RAW && git fetch -q origin main || exit 1
[ -e "$M" ] && mv "$M" "$M.old_$(date +%s)"; mkdir -p $M && cd $M || exit 1
git -C $RAW archive origin/main I1158-dh370/audit | tar -x -C $M
git -C $RAW archive origin/main I1159-dh370/step5-F3/step_logs | tar -x -C $M
A=$M/I1158-dh370/audit
cp $A/audit.tsv $M/audit_dh370.tsv
if [ "$MODE" != base ]; then
  cp $L/results/w_*.json $A/results/
  cp -r $L/new/w_* $A/new/
  cp $L/tools/units_w.py $A/
fi
cp $L/tools/audit_run_win.py $A/audit_run.py          # the port (its compare code is the original's) in place of audit_run.py
cd $A
echo "classify at $(git -C /d/choptuik-i1158w rev-parse --short=8 HEAD), F3 $M/I1159-dh370/step5-F3, mode $MODE"
$PYW classify.py D:/choptuik-i1158w $M/I1159-dh370/step5-F3 > audit_new.tsv 2> classify_new.err; echo "classify exit $?"
OUT=$L/merge_$MODE; mkdir -p $OUT
MW=D:/choptuik-i1158-audit-work/merge_$MODE; AW=$MW/I1158-dh370/audit; OW=D:/choptuik-i1098-raw-live/I1158-win2/audit-long/merge_$MODE
cp audit_new.tsv classify_new.err $OUT/
$PYW - <<EOF
import csv
a = {r["file"]: r for r in csv.DictReader(open("$MW/audit_dh370.tsv", encoding="utf-8"), delimiter="\t")}
b = {r["file"]: r for r in csv.DictReader(open("$AW/audit_new.tsv", encoding="utf-8"), delimiter="\t")}
import importlib.util, sys
changed = [f for f in b if f in a and any(a[f][k] != b[f][k] for k in ("status", "size", "note", "unit", "command"))]
mine = []
if "$MODE" != "base":
    spec = importlib.util.spec_from_file_location("units_w", "$AW/units_w.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for u in m.UNITS:
        for o in u["outs"]:
            mine.append(o if isinstance(o, str) else (o[1] if len(o) > 1 and o[1] else o[0]))
    cols = list(next(iter(b.values())).keys())
    with open("$OW/audit_long_rows.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, cols, delimiter="\t", lineterminator="\n"); w.writeheader()
        for f in sorted(set(mine)):
            w.writerow(b[f])
with open("$OW/audit_changed_rows.txt", "w", encoding="utf-8") as fh:
    fh.write(f"rows in dh370's audit.tsv: {len(a)}; in this table: {len(b)}; rows that differ (status, size, note, unit or command): {len(changed)}\n")
    for f in changed:
        tag = "mine" if f in mine else "other"
        fh.write(f"{tag}\t{f}\t{a[f]['status']} -> {b[f]['status']}\n")
print(open("$OW/audit_changed_rows.txt", encoding="utf-8").read()[:3000])
EOF
tail -n 14 $OUT/classify_new.err
