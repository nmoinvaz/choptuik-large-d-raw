"""#1177 / #1220: the records of the below-D-216 solves as folders the exporter's loader reads (DIRECT_DIRS pattern I1177-*/*/D*/record):
python mkrec_below216.py PUSH_ROOT NAME RUN_DIR D_STR KIND
PUSH_ROOT: the raw push worktree; RUN_DIR: the run's folder (record.jsonl, tail/); writes PUSH_ROOT/I1177-win2/below216_records/D<D_STR>/record/{direct_s.jsonl, state npz, README.md}
KIND: walk (degree-2 start) or chain (chain-started jump, I1220). The state's git blob must equal the record's state_blob, or it stops."""
import hashlib
import json
import os
import shutil
import sys

push, name, run, dstr, kind = sys.argv[1:6]
rec_path = os.path.join(run, "record.jsonl")
rec = json.loads(open(rec_path).read().strip().splitlines()[-1])
state = rec["state"]
sp = os.path.join(run, "tail", state)
data = open(sp, "rb").read()
blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()
assert blob == rec["state_blob"], (blob, rec["state_blob"])
rdata = open(rec_path, "rb").read()
rblob = hashlib.sha1(b"blob %d\0" % len(rdata) + rdata).hexdigest()
out = os.path.join(push, "I1177-win2", "below216_records", f"D{dstr}", "record")
os.makedirs(out, exist_ok=True)
shutil.copyfile(sp, os.path.join(out, state))
shutil.copyfile(rec_path, os.path.join(out, "direct_s.jsonl"))
ks = os.path.join(run, "tail", "release_ls.jsonl")
src_run = f"I1220-win2/{name}" if "I1220-win2" in run.replace(os.sep, "/") else f"I1177-win2/below216/{name}"
subdir = next(l.split("\t")[1] for l in open(os.path.join(os.path.dirname(os.path.abspath(run)), "loop2", "states.tsv")) if l.split("\t")[0] == dstr)
how = ("the jump started from the stored chain state at this D (" + subdir + "), the h5 to h13 release and the tail from it (#1220)") if kind == "chain" else \
    "the degree-2 guess from the three nearest M 32 h13 states, the jump, h5-h11, h13, the M 48 tail and k* (#1177's walk below D 216)"
open(os.path.join(out, "README.md"), "w", encoding="utf-8").write(
    f"# I1177-win2/below216_records/D{dstr}/record: the ladder record of the full solve at D {dstr} below D 216, for the Delta tables\n\n"
    f"`direct_s.jsonl` is `record.jsonl` of `{src_run}` (git blob `{rblob}`), made by hp/ladder_record.py of d40a9c62 through make_records_win2.sh; "
    f"`{state}` is its `tail/` state (git blob `{blob}`, the record's `state_blob`).\n"
    f"Method: {how}. Delta {rec['Delta']}, err_sum {rec['err_sum']}.\n"
    f"Graded as the walk grades its points (B1 to B3, G; grade.txt in the run folder, criteria in I1177-win2/step3/plan_below216.md"
    + (" and I1220-win2/criteria.md sections 25, 26 and 28 to 30, grades in I1220-win2/loop2/grade" if kind == "chain" else "") + "). "
    "They are copied here so that the loader (hp/export_delta_all.py, DIRECT_DIRS, pattern `I1177-*/*/D*/record`) reads them from this folder.\n")
print(f"D{dstr}: record blob {rblob}, state {state} blob {blob}, Delta {rec['Delta'][:30]}, err_sum {rec['err_sum']:.3e}")
