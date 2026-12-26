"""record.py OUT D J_STATE_A J_STATE_B LOG... : append a walk.jsonl record from state files solved by check.py
The record's three solves are J_STATE_B's M - 16 neighbour, J_STATE_B (M) and the M + 8 state: given as LOG:STATE, three of them.
M_step is the M + 8 value minus J_STATE_B's, J_step J_STATE_B's minus J_STATE_A's."""
import json, math, os, re, sys, time
sys.path.insert(0, "/Users/nathan/Source/out-1326s4low/dd/src/solver/inner_conv")
import series_low as S

out, D, ja, jb = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]


def delta(path):
    return 2 * math.pi / S.L.read(path)[3]


solves, states = [], []
for arg in sys.argv[5:]:
    log, state = arg.split(":")
    M, J, a = S.L.read(state)[:3]
    text = open(log).read()
    end = re.search(rf"D {D} M {M} J {J} a [0-9.]+: Delta ([0-9.]+), ([0-9.]+) s, exit 0", text)
    assert end and abs(float(end[1]) - delta(state)) < 1e-11, f"{log} does not end with the value of {state}"
    solves.append(dict(M=M, J=J, wide=False, seconds=float(end[2]), steps=len(re.findall(r"^it ", text, re.M)), exit=0,
                       Delta=delta(state), A=float(re.findall(r" A ([0-9.]+) ", text)[-1])))
    states.append(os.path.basename(state))
assert S.L.read(ja)[0] == S.L.read(jb)[0] and states[1] == os.path.basename(jb) and S.L.read(ja)[1] < S.L.read(jb)[1]
M, J, a = solves[2]["M"], solves[2]["J"], S.L.read(os.path.join(out, "states", states[2]))[2]
rec = {"solution": 4, "D": D, "Delta": f"{solves[2]['Delta']:.12f}", "M_step": solves[2]["Delta"] - solves[1]["Delta"],
       "J_step": solves[1]["Delta"] - delta(ja), "M": M, "J": J, "a": a, "states": states, "solves": solves,
       "utc": time.strftime("%Y-%m-%d %H:%M", time.gmtime())}
log = f"{out}/walk.jsonl"
with open(log) as f: assert not any((r["solution"], r["D"]) == (4, D) for r in map(json.loads, f)), f"D {D} is already recorded"
with open(log, "a") as f: f.write(json.dumps(rec) + "\n")
print(f"D {D}: Delta {rec['Delta']}  M {rec['M_step']:+.2e}  J {rec['J_step']:+.2e}  M {M} J {J}")
