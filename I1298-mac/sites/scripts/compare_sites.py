"""compare_sites.py <sites dir> <tag a> <tag b> [--root=<checkout>]: diff two runs of site_run.sh, exit 1 on any difference.

Compared: the exit status, stdout, stderr without the lines of /usr/bin/time -l, and every file either run wrote in the
checkout (a file a run did not list is the committed one, read with git show HEAD:<path>). Timings are masked first
(TIMING below: elapsed seconds the scripts print); "raw" says whether the texts were identical before masking.
"""
import difflib
import os
import re
import subprocess
import sys

TIME = re.compile(r"^\s*(\d+\.\d+ real\s|\d+\s{2,}\S.*$|\d+\s+\w[\w ()-]*$)")   # /usr/bin/time -l's summary lines
TIMING = [re.compile(p) for p in (
    r"\[\d+(\.\d+)? ?s\]",                    # [76 s], [0.4s]
    r"\(\d+(\.\d+)? ?s\)",                    # (1 s)
    r"\[\d+(\.\d+)?s(, [^\]]*)?\]",           # [12s], [12s, ...]
    r"\b(in|time|took|elapsed|wall)[ =:]+\d+(\.\d+)? ?(s|sec|min)\b",
    r"\b\d+(\.\d+)? ?(s|min) (wall|elapsed|cpu)\b",
    r'"seconds": \d+(\.\d+)?(e-?\d+)?',      # p2b_lc's JSON
)]


def mask(s):
    for p in TIMING:
        s = p.sub("<t>", s)
    return s


def text(path):
    return open(path, encoding="utf-8", errors="replace").read() if os.path.exists(path) else None


def files(d, tag):
    """{path in the checkout: path of the copy} for every file the run wrote, and {path: status} (differs or new)"""
    out, st = {}, {}
    for line in (text(os.path.join(d, f"{tag}.files.txt")) or "").splitlines():
        s, rel = line.split(" ", 1)
        out[rel], st[rel] = os.path.join(d, f"{tag}.files", rel), s
    return out, st


def committed(root, rel):
    r = subprocess.run(["git", "-C", root, "show", f"HEAD:{rel}"], capture_output=True)
    return r.stdout.decode("utf-8", "replace") if r.returncode == 0 else None


def main():
    d, a, b = sys.argv[1:4]
    root = next((x.split("=", 1)[1] for x in sys.argv[4:] if x.startswith("--root=")), None)
    n_diff = 0

    def cmp(name, ta, tb, drop_time=False):
        nonlocal n_diff
        if ta is None or tb is None:
            print(f"{name}: missing in {'a' if ta is None else 'b'}")
            n_diff += 1
            return
        la, lb = ta.splitlines(), tb.splitlines()
        if drop_time:
            la, lb = [x for x in la if not TIME.match(x)], [x for x in lb if not TIME.match(x)]
        raw = la == lb
        ma, mb = [mask(x) for x in la], [mask(x) for x in lb]
        diff = list(difflib.unified_diff(ma, mb, f"{a}", f"{b}", n=0, lineterm=""))
        nt = sum(1 for x, y in zip(la, lb) if x != y and mask(x) == mask(y)) if len(la) == len(lb) else "?"
        state = "identical" if raw else ("identical after masking timings (%s lines)" % nt if not diff else "DIFFERENT")
        print(f"{name}: {len(la)} vs {len(lb)} lines, {state}")
        for x in diff[:16]:
            print("   " + x[:300])
        n_diff += bool(diff)

    cmp("rc", text(os.path.join(d, f"{a}.rc")), text(os.path.join(d, f"{b}.rc")))
    cmp("stdout", text(os.path.join(d, f"{a}.out")), text(os.path.join(d, f"{b}.out")))
    cmp("stderr", text(os.path.join(d, f"{a}.err")), text(os.path.join(d, f"{b}.err")), drop_time=True)
    (fa, _), (fb, _) = files(d, a), files(d, b)
    for rel in sorted(set(fa) | set(fb)):
        ta = text(fa[rel]) if rel in fa else committed(root, rel)
        tb = text(fb[rel]) if rel in fb else committed(root, rel)
        cmp(f"file {rel}", ta, tb)
    print(f"compare {a} {b}: {'IDENTICAL' if not n_diff else 'DIFFERENT'}")
    sys.exit(1 if n_diff else 0)


if __name__ == "__main__":
    main()
