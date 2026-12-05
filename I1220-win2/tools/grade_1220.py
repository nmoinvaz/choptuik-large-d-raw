"""#1220: grade the chain-started jumps and gates against the pass rule of I1220-win2/criteria.md (written before the run).
python grade_1220.py RAW_I1220 REF_DIR [--mutate=dist|iters]
RAW_I1220 holds D206.0, D216.13125, D228.13125 (jump + gate), C1_D206.0_from_D207 and C2_D206.0_p_x1.01 (jump only).
REF_DIR holds the degree-2 references' logs: D206 from I1177-win2/below216/D206.0, P3 and P2 from I1177-mm5/below250 (ref1220/P3, P2).
Exit 0 when R1-R3 hold at every D and C1, C2 and the mutation each fire."""
import re
import sys

from mpmath import mp, mpf

mp.dps = 60
raw, ref = sys.argv[1], sys.argv[2]
mut = next((a.split("=")[1] for a in sys.argv[3:] if a.startswith("--mutate=")), "")
REF = {  # D name -> (jump.log of the degree-2 start, ks gate of the degree-2 start)
    "D206.0": ("C:/Users/nathan/Source/raw-i1177-win2/I1177-win2/below216/D206.0/jump/jump.log", 740),
    "D216.13125": (f"{ref}/P3/jump.log", 760),
    "D228.13125": (f"{ref}/P2/jump.log", 770),
}


def read(path):
    t = open(path, encoding="utf-8").read()
    st = re.search(r"start: max \|F\| ([0-9.e+\-]+), Delta ([0-9.]+)", t)
    cv = re.search(r"^  converged; Delta ([0-9.]+)", t, re.M)
    bl = re.search(r"max \|F\| per block ([0-9.e+\- ]+)", t)
    return dict(F=float(st.group(1)), start=mpf(st.group(2)), conv=mpf(cv.group(1)) if cv else None,
                its=len(re.findall(r"^  it \d+: \|F\|", t, re.M)), blocks=bl.group(1).split() if bl else [])


def gate(path):
    g = open(path, encoding="utf-8").read()
    m = re.findall(r"^gate ks (\d+)", g, re.M)
    ch = [float(x) for x in re.findall(r"residual change ([0-9.e+\-]+)", g)]
    return (int(m[-1]) if m else None), (ch[-1] if ch else None)


bad = []


def ok(name, good, text):
    print(("ok   " if good else "FAIL ") + f"{name}: {text}")
    if not good:
        bad.append(name)


def rules(D, c, r, gk, rgk):
    """R1-R3 as (name, holds, text) for a chain start c against the reference r"""
    dist = abs(c["start"] - c["conv"]) + (mpf("1e-9") if mut == "dist" else 0)
    rd = abs(r["start"] - r["conv"])
    its = 4 if mut == "iters" else c["its"]      # the mutation: the limit (3) plus one
    return [("R1", dist <= rd / 100, f"Delta distance {mp.nstr(dist, 4)} vs {mp.nstr(rd / 100, 4)} (1/100 of the degree-2 start's {mp.nstr(rd, 4)}): {mp.nstr(rd / dist, 3)}x nearer"),
            ("R2", c.get("converged", c["conv"] is not None) and its <= 3, f"{its} iterations (degree-2 start: {r['its']})"),
            ("R3", gk is not None and abs(gk - rgk) <= 100, f"ks gate {gk} (reference {rgk})")]


for D, (rp, rgk) in REF.items():
    c, r = read(f"{raw}/{D}/jump/jump.log"), read(rp)
    gk, gc = gate(f"{raw}/{D}/jump/ks_gate.log")
    for n, g, t in rules(D, c, r, gk, rgk):
        ok(f"{n} {D}", g, t)
    print(f"info {D}: start max|F| {c['F']:.3e} vs degree-2 start {r['F']:.3e} ({r['F'] / c['F']:.2e}x); blocks {' '.join(c['blocks'])} vs {' '.join(r['blocks'])}; "
          f"gate last change {gc}; converged Delta {mp.nstr(c['conv'], 22)} vs the degree-2 start's {mp.nstr(r['conv'], 22)}: {mp.nstr(c['conv'] - r['conv'], 4)}")

# controls: each must FAIL the rule (this run's fail is what the grader counts as "fires")
c1, c2 = read(f"{raw}/C1_D206.0_from_D207/jump/jump.log"), read(f"{raw}/C2_D206.0_p_x1.01/jump/jump.log")
base = read(f"{raw}/D206.0/jump/jump.log")
r206 = read(REF["D206.0"][0])
c1["converged"] = c1["conv"] is not None
c2["converged"] = c2["conv"] is not None
c1["conv"] = c1["conv"] or base["conv"]        # C1 did not converge: its distance is taken from D 206's chain-started converged jump
fires = {}
for name, c in (("C1", c1), ("C2", c2)):
    res = rules("D206.0", c, r206, 740, 740)
    fails = [n for n, g, t in res if not g]
    fires[name] = bool(fails)
    print(f"control {name}: {'FIRES (fails ' + ', '.join(fails) + ')' if fails else 'DOES NOT FIRE (R1, R2 hold)'}; "
          + "; ".join(t for n, g, t in res[:2]) + f"; start max|F| {c['F']:.3e}, iterations {c['its']}, converged {c['converged']}")
print("mutation:", mut or "none")
print("failed:", ", ".join(bad) if bad else "none")
print("controls firing:", ", ".join(k for k, v in fires.items() if v) or "none", "| not firing:", ", ".join(k for k, v in fires.items() if not v) or "none")
sys.exit(1 if bad or not all(fires.values()) else 0)
