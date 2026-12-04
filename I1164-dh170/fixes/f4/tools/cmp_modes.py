"""python3 cmp_modes.py DIR_A DIR_B: per command, whether stdout is byte-equal and, for each JSON a command wrote, leaves
differing and the largest relative difference (the keys time/sec/wall/elapsed dropped)."""
import glob, json, os, sys, subprocess
A, B = sys.argv[1:3]
JD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "f1", "jdiff.py")
for fa in sorted(glob.glob(os.path.join(A, "*", "*.stdout")), key=lambda p: (os.path.basename(p)[0], int(os.path.basename(p).split(".")[1]))):
    fb = fa.replace(A, B)
    base = os.path.basename(fa)[:-len(".stdout")]
    if not os.path.exists(fb):
        print(base, "missing in B"); continue
    same = open(fa, "rb").read() == open(fb, "rb").read()
    line = f"{base:5s} stdout {'equal' if same else 'DIFFERS'}"
    if not same:
        la, lb = open(fa, errors="replace").read().splitlines(), open(fb, errors="replace").read().splitlines()
        nd = sum(1 for x, y in zip(la, lb) if x != y) + abs(len(la) - len(lb))
        line += f" ({nd} of {max(len(la), len(lb))} lines)"
    print(line)
    for ja in sorted(glob.glob(fa[:-len("stdout")] + "*.json")):
        jb = ja.replace(A, B)
        if os.path.exists(jb):
            try:
                out = subprocess.run([sys.executable, JD, ja, jb], capture_output=True, text=True).stdout.strip().split(": ", 1)[-1]
            except Exception as e:
                out = f"error {e}"
            print("      ", os.path.basename(ja)[len(base) + 1:], out)
