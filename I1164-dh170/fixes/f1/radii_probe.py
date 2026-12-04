"""python3 radii_probe.py CHECKOUT/solver/proof JDIFF: why 21 of 133 leaves of b5_bounds_k0.3_Z0.0085.json move by up to 1.3e-9 when
the cell radii power is routed through detla. Runs b5_bounds.py on copies in which the last cell radius (the one the old and the
new power disagree on, 2.9e-58 relative) is replaced, and prints the leaf difference to the routed output. A change of 6e-58 and a
change of 1e-51 move the same 21 leaves by the same amount, so the response is a step (a 30-bit mag rounding), not proportional."""
import os, shutil, subprocess, sys, tempfile
src, jdiff = sys.argv[1:3]
A = "radii = [R0 * la.pow_arb(arb(Z) / R0, arb(i) / n_r) for i in range(n_r + 1)]"
V = {"new": A,
     "old (DETLA_LA_OFF=pow)": A,
     "last radius exact Z": A + "\n    radii[n_r] = arb(Z)",
     "last radius mid * (1 + 2^-190)": A + "\n    radii[n_r] = arb(radii[n_r].mid()) * (1 + arb(2) ** -190)",
     "last radius mid * (1 + 2^-170)": A + "\n    radii[n_r] = arb(radii[n_r].mid()) * (1 + arb(2) ** -170)"}
tmp = tempfile.mkdtemp()
shutil.copytree(src, os.path.join(tmp, "proof"), ignore=shutil.ignore_patterns("__pycache__"))
os.chdir(os.path.join(tmp, "proof"))
text = open("b5_bounds.py").read()
assert text.count(A) == 1
out = {}
for i, (k, v) in enumerate(V.items()):
    open("b5_probe.py", "w").write(text.replace(A, v))
    env = dict(os.environ, **({"DETLA_LA_OFF": "pow"} if k.startswith("old") else {}))
    subprocess.run([sys.executable, "b5_probe.py", "--kappa=0.3", "--Z=0.0085", f"--json={tmp}/{i}.json"], env=env, check=True,
                   capture_output=True)
    out[k] = f"{tmp}/{i}.json"
for k in list(V)[1:]:
    print(f"{k:34s} vs new:", subprocess.run([sys.executable, jdiff, out[k], out["new"], "x"], capture_output=True, text=True).stdout.split(": ", 1)[1].strip())
