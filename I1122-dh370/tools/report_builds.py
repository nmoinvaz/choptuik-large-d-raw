#!/usr/bin/env python3
"""Markdown table of the Linux builds in a raw folder (#1122): wall, peak RSS and exit of each build_*/ and the sampled peak.

    python3 report_builds.py DIR
"""
import glob
import os
import re
import sys


def main(d):
    print("| build | start (UTC) | wall | peak RSS (`time -v`, largest process) | sampled peak, largest rustc | exit |")
    print("|---|---|---:|---:|---:|---|")
    for b in sorted(glob.glob(os.path.join(d, "build_*"))):
        rd = lambda n: open(os.path.join(b, n)).read() if os.path.exists(os.path.join(b, n)) else ""  # noqa: E731
        env, tm, ex = rd("env.txt"), rd("time.txt"), rd("exit.txt").strip()
        st = re.search(r"start (\S+ \S+)", env)
        wall = re.search(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): (\S+)", tm)
        rss = re.search(r"Maximum resident set size \(kbytes\): (\d+)", tm)
        peak = 0
        for line in rd("sample.log").splitlines():
            m = re.search(r"rustc_rss_kB (\d+)", line)
            if m:
                peak = max(peak, int(m.group(1)))
        print(f"| {os.path.basename(b)} | {st.group(1) if st else '?'} | {wall.group(1) if wall else 'n/a'} | "
              f"{int(rss.group(1)) * 1024 / 1e9:.2f} GB | {peak * 1024 / 1e9:.2f} GB | {ex or 'stopped by hand'} |"
              if rss else f"| {os.path.basename(b)} | {st.group(1) if st else '?'} | n/a | n/a | {peak * 1024 / 1e9:.2f} GB | {ex or 'stopped by hand'} |")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
