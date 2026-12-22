"""a saved set loaded again: the box of the set before the save and after the load, component by component"""
import os, subprocess, sys
O = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.expanduser("~/Source/choptuik-sa-i360/solver/proof/capd_flow"))
import flow_io as F, box_test as T
S = F.S
exe, M, log, num = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
A = F.read_log(log)[0]
for item in sys.argv[5:]:
    tag, fn = item.split("=")
    out = subprocess.run(["nice", "-n", "10", exe, M, "c0", fn, f"{O}/m7_in/none.txt", f"--num={num}", "--prec=128", "--order=24", "--tol=1e-20"], capture_output=True, text=True).stdout
    open("/tmp/claude-reload.log", "w").write(out)
    B = F.read_log("/tmp/claude-reload.log")[0]["start"]
    a = A[tag]
    r = sorted(((float(S.rad(B[i]) / S.rad(a[i])), T.comp_name(int(M), i), float(S.rad(a[i]))) for i in a), reverse=True)
    print(tag, "equal", sum(a[i] == B[i] for i in a), "contains the old box", all(B[i][0] <= a[i][0] and a[i][1] <= B[i][1] for i in a), "radius after / before: median %.4f," % r[len(r) // 2][0], ", ".join("%s %.4f" % (v[1], v[0]) for v in r[:3]), flush=True)
