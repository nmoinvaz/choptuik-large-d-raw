"""third_zero.py points|locate with every tune child under a 600 s limit (SIGALRM); a point that hits it gets no record.
usage: limited.py points|locate [third_zero.py options]"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.expanduser("~/Source/choptuik-1326x3/solver/inner_stokes"))
import third_zero as T  # noqa: E402

LIMIT = int(os.environ.get("TUNE_LIMIT", "600"))
P = subprocess.Popen


class Limited(P):
    def __init__(self, cmd, **kw):
        super().__init__(["perl", "-e", f"alarm {LIMIT}; exec @ARGV"] + list(cmd), **kw)


subprocess.Popen = Limited
sys.exit({"points": T.points, "locate": T.locate}[sys.argv[1]](sys.argv[2:]))
