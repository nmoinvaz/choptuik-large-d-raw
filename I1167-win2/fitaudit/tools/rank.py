"""rank.py: the scripts of main that call numpy's lstsq, solve or polyfit, by how much of the notes quote them."""
import os, re, subprocess, sys, json

REPO = "D:/choptuik-i1167"
files = subprocess.run(["git", "-C", REPO, "ls-files", "*.py"], capture_output=True, text=True).stdout.split()
pat = re.compile(r"(np|numpy)\.(linalg\.)?(lstsq|solve|polyfit)|linalg\.(lstsq|solve)\(|[^a-z_]polyfit\(|[^a-z_]lstsq\(")
fitters = []
for f in files:
    try:
        t = open(os.path.join(REPO, f), encoding="utf-8", errors="replace").read()
    except OSError:
        continue
    n = len(pat.findall(t))
    if n:
        fitters.append((f, n))
done = {"gamma_compare.py", "values_table.py", "lowD_max.py", "dd_fits.py", "rational_fit.py", "fit_gamma.py", "fit_inf.py", "fit_audit.py", "la.py"}
docs = []
for root in ("notes", "proof", "paper", "hp", "solver"):
    for dp, dn, fn in os.walk(os.path.join(REPO, root)):
        for x in fn:
            if x.endswith(".md"):
                docs.append(os.path.join(dp, x))
docs += [os.path.join(REPO, x) for x in ("GAMMA.md", "PROOF.md", "ALGORITHM.md", "README.md")]
text = {}
for d in docs:
    text[d] = open(d, encoding="utf-8", errors="replace").read().splitlines()
num = re.compile(r"\d+\.\d{3,}|\d\.\d+e[-+]?\d+|\d+×10")
rows = []
for f, n in fitters:
    b = os.path.basename(f)
    if b in done:
        continue
    pb = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(b) + r"(?![A-Za-z0-9_])")
    stem = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(b[:-3]) + r"(?![A-Za-z0-9_])")
    lines = 0; nums = 0; where = {}
    for d, L in text.items():
        rel = os.path.relpath(d, REPO).replace("\\", "/")
        hit = 0
        for i, l in enumerate(L):
            if pb.search(l):
                hit += 1
                nums += len(num.findall(" ".join(L[i:i + 4])))
        if hit:
            where[rel] = hit
            lines += hit
    rows.append((f, n, lines, nums, where))
rows.sort(key=lambda r: (-r[3], -r[2], r[0]))
json.dump(rows, open(sys.argv[1], "w"), indent=0)
print(len(fitters), "scripts with fits;", sum(1 for r in rows if r[2]), "named in a document")
for f, n, lines, nums, where in rows[:70]:
    print(f"{f:55s} fits {n:3d} mention-lines {lines:3d} numbers {nums:4d}  {', '.join(f'{k}:{v}' for k, v in list(where.items())[:3])}")
