"""Start and end of every run stopped or failed, from its stdout: D, M, start file, first max|F|, last Delta, last max|F| or |g|."""
import glob, json, os, re, sys

O = sys.argv[1]
files = sorted(glob.glob(O + "/drifted/*/*.stdout")) + [O + "/m5_D63.246r.stdout", O + "/m5_D92r.stdout"]
for f in files:
    t = open(f).read()
    head = re.search(r"solve D (\S+) M (\d+) .*ks (\d+) .*route reduced from (\S+)", t)
    D, M, ks, start = head.groups()
    first = re.search(r"step 0: max\|F\| (\S+)", t)
    red = re.findall(r"reduced (\d+): weak \d+ \|g\| (\S+) .*?Delta (\S+)", t)
    plain = re.findall(r"step \d+: max\|F\| (\S+)", t)
    done = re.search(r"converged (\w+) max\|F\| (\S+) Delta (\S+)", t)
    end = "ended max|F| %s Delta %s (converged %s)" % (done[2], done[3][:12], done[1]) if done else (
        "stopped after reduced %s: |g| %s Delta %s; last printed max|F| %s" % (red[-1] + (plain[-1],)) if red else
        "stopped at the plain steps, max|F| %s" % plain[-1])
    print("%-24s D %-6s M %s ks %-4s from %s; first max|F| %s; %s" % (
        os.path.relpath(f, O)[:-7], D, M, ks, start, first[1] if first else "none", end))
