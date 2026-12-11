#!/usr/bin/env python3
"""First-add commit time (UTC) in the raw repository's origin/main of each tilted row's source file (data dating for the blind check)."""
import csv, subprocess, sys, datetime, os
RAW = os.path.expanduser("~/choptuik-large-d-raw")
out = csv.writer(open(sys.argv[2], "w", newline=""))
out.writerow(["D", "M", "source", "first_commit", "first_commit_utc"])
for r in csv.DictReader(open(sys.argv[1])):
    p = subprocess.run(["git", "-C", RAW, "log", "origin/main", "--diff-filter=A", "--format=%h %cI", "--", r["source"]],
                       capture_output=True, text=True, timeout=300)
    lines = [l for l in p.stdout.splitlines() if l.strip()]
    if lines:
        h, t = lines[-1].split()   # oldest add
        u = datetime.datetime.fromisoformat(t).astimezone(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    else:
        h, u = "", "not found"
    out.writerow([r["D"], r["M"], r["source"], h, u])
    sys.stdout.write(f"{r['D']} {r['M']} {h} {u}\n"); sys.stdout.flush()
