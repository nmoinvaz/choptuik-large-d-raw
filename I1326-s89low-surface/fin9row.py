"""Append solution 9's D 19 record to walk9/walk.jsonl from its states and solver log.  The M step is M 81 less M 73 at J 1200, the J step J 1600 less
J 1380 at M 81, the a step a 0.0479 less 0.0499 at J 1600."""
import json, math, re, sys, time

sys.path.insert(0, r"C:\Users\nathan\Source\choptuik-1326s89\solver\inner_conv")
import ladder_n as L

O = "C:/Users/nathan/Source/out-1326s89/walk9"


def delta(M, J, a):
    return 2 * math.pi / L.read(f"{O}/states/s9_D19_M{M}_J{J}_a{a}.txt")[3]


with open(f"{O}/walk.jsonl") as f:
    assert not any(json.loads(line)["D"] == "19" for line in f), "D 19 is recorded already"
with open(f"{O}/solver.log", errors="replace") as f:
    runs = re.findall(r"== solution 9 D 19 M (\d+) J (\d+) a (\S+): exit (\d+), (\d+) s", f.read())
assert all(r[3] == "0" for r in runs), runs
value = delta(81, 1600, "0.0499")
M_step = delta(81, 1200, "0.0499") - delta(73, 1200, "0.0499")
J_step = value - delta(81, 1380, "0.0499")
a_step = delta(81, 1600, "0.0479") - value
counts = abs(M_step) < 1e-6 and abs(J_step) < 1e-6 and abs(a_step) < 1e-6
seconds = next(int(s) for M, J, a, _, s in runs if (M, J, float(a)) == ("81", "1600", 0.0499))
record = dict(solution=9, D="19", Delta=f"{value:.12f}", M=81, J=1600, a=0.0499, a_other=0.0479, M_step=M_step, J_step=J_step, a_step=a_step, M_step_J=1200,
              counts=counts, state="s9_D19_M81_J1600_a0.0499.txt", seconds=seconds, point_seconds=sum(int(r[4]) for r in runs),
              utc=time.strftime("%Y-%m-%d %H:%M", time.gmtime()))
with open(f"{O}/walk.jsonl", "a") as f:
    f.write(json.dumps(record) + "\n")
print(f"D 19: Delta {record['Delta']}  M step {M_step:+.1e}  J step {J_step:+.1e}  a step {a_step:+.1e}  counts {counts}  solves {record['point_seconds']} s")
