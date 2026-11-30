#!/usr/bin/env python3
"""report_far_selftest.py FARDIR: report_far.py must exit 0 on FARDIR's records and 1 on two mutated copies (one output hash changed;
one control marked as not fired). Exits 1 if any of the three behaves otherwise."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

d = Path(sys.argv[1])
rep = Path(__file__).with_name("report_far.py")
rd = lambda p: [json.loads(x) for x in p.read_text().splitlines()]  # noqa: E731


def run(a, g):
    with tempfile.TemporaryDirectory() as t:
        for v, rows in (("AJ", a), ("GJ", g)):
            (Path(t) / f"far_{v}.jsonl").write_text("\n".join(json.dumps(x) for x in rows) + "\n")
        return subprocess.run([sys.executable, str(rep), t], capture_output=True, text=True).returncode


A, G = rd(d / "far_AJ.jsonl"), rd(d / "far_GJ.jsonl")
bad = [dict(x) for x in G]
i = next(i for i, x in enumerate(bad) if x.get("name") == "od jvp_s" and not x["warmup"])
bad[i]["sha"] = bad[i]["sha"][:-1] + ("0" if bad[i]["sha"][-1] != "0" else "1")
unfired = [dict(x) for x in G]
j = next(i for i, x in enumerate(unfired) if "control" in x)
unfired[j]["fired"] = False
got = (run(A, G), run(A, bad), run(A, unfired))
print("exit codes on the records, a changed hash, an unfired control:", got, "(want 0, 1, 1)")
sys.exit(0 if got == (0, 1, 1) else 1)
