"""per thread of a macOS `sample` report: its total samples and the samples under each key frame"""
import re, sys
KEYS = ["block_state_at", "taylor_path", "right_state", "left_state", "solve_c2", "solve_lanes", "residual",
        "psynch_cvwait", "semaphore_wait", "mode_matrix_c", "horizon_lus", "project_columns", "dot"]
for path in sys.argv[1:]:
    print("==", path.rsplit("/", 1)[-1])
    lines = open(path).read().split("Call graph:")[1].split("Total number in stack")[0].splitlines()
    cur = None
    for ln in lines:
        m = re.match(r"^    (\d+) Thread_(\d+)", ln)
        if m:
            if cur: print(" ", cur[0], cur[1], {k: v for k, v in cur[2].items() if v})
            cur = [m.group(2), int(m.group(1)), {k: 0 for k in KEYS}]
            continue
        m = re.match(r"^[\s+!:|]*?(\d+) (\S+)", ln)
        if cur and m:
            for k in KEYS:
                if k in m.group(2) and int(m.group(1)) > cur[2][k] and "::" + k in "::" + m.group(2).split("::")[-2] if "::" in m.group(2) else k in m.group(2):
                    cur[2][k] = max(cur[2][k], int(m.group(1)))
    if cur: print(" ", cur[0], cur[1], {k: v for k, v in cur[2].items() if v})
