"""compare_stored.py: every stored c1check log against the rerun with the new code (the margin lines removed)."""
import glob, os, re, subprocess, sys

S = os.path.dirname(os.path.abspath(__file__))
REPO = "D:/choptuik-i1167"
RUN = os.path.join(S, "out2")


def keep(text):
    return [l.rstrip() for l in text.splitlines() if l.startswith("row ") or "PLANTED TRUTH" in l or "MUTATION nov" in l]


def read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return keep(fh.read())


def repo_log(path):
    return keep(subprocess.run(["git", "-C", REPO, "show", "HEAD:" + path], capture_output=True, text=True,
                               encoding="utf-8").stdout)


def verdict(lines):
    v = [l for l in lines if "PLANTED TRUTH" in l or "MUTATION nov" in l]
    return v[-1].split(":")[-1].strip() if v else "none"


def radii(lines):
    return [re.search(r"set radius (\S+);", l).group(1) for l in lines if l.startswith("row ")]


def pattern(lines):
    return [re.sub(r"set radius \S+;", "", l) for l in lines if l.startswith("row ")]


rows = []
stored = {}
for f in sorted(glob.glob(os.path.join(S, "stored2", "*.log"))):
    stored[os.path.basename(f).replace("@", "/")] = read(f)
stored["solver/proof/lemmas_M_runs/c1check_M3_cert.log"] = repo_log("solver/proof/lemmas_M_runs/c1check_M3_cert.log")
stored["solver/proof/lemmas_M_runs/c1check_M3_cert_nov.log"] = repo_log("solver/proof/lemmas_M_runs/c1check_M3_cert_nov.log")

M3 = ("r1_clean", "r1_nov")
M5 = ("m5_clean", "m5_nov")
rules = [  # (stored name regexp, nov?, rerun log, what it is)
    (r"cover_M3_c1check_nov\.log|c1check_M3_cert_nov\.log|cover_c1check_mut(_b)?\.log|c1check___mutate_nov\.log", True, "r1_nov", "M = 3 cert, h 1.1e-9"),
    (r"cover_M3_c1check\.log|c1check_M3_cert\.log|cover_c1check(_b)?\.log|I1155-dh370/lemma6b1_c1check\.log", False, "r1_clean", "M = 3 cert, h 1.1e-9"),
    (r"cover_M5_c1check_nov\.log|I37-macm3/c1check_nov\.log|lemma6b1_c1check_M5_nov\.log", True, "m5_nov", "M = 5 cert, h 1e-18"),
    (r"cover_M5_c1check\.log|I37-macm3/c1check\.log|lemma6b1_c1check_M5\.log", False, "m5_clean", "M = 5 cert, h 1e-18"),
    (r"I112-macm3/c1check_nov_h1e-9\.log", True, "m5h9_nov", "M = 5, h 1e-9"),
    (r"I112-macm3/c1check_h1e-9\.log", False, "m5h9_clean", "M = 5, h 1e-9"),
    (r"C1CTRL_c1check_exc1_nov\.log", True, "c1ctrl1_nov", "excited zero 1, h 1e-9"),
    (r"C1CTRL_c1check_exc1\.log", False, "c1ctrl1_clean", "excited zero 1, h 1e-9"),
    (r"C1CTRL_c1check_exc2_nov\.log", True, "c1ctrl2_nov", "excited zero 2, h 1e-9"),
    (r"C1CTRL_c1check_exc2\.log", False, "c1ctrl2_clean", "excited zero 2, h 1e-9"),
    (r"H2_c1check_exc1_nov\.log", True, "exc1_nov", "excited zero 1, h 1e-11"),
    (r"(H2_c1check_exc1|I1079_h2_c1check_exc1)\.log", False, "exc1_clean", "excited zero 1, h 1e-11"),
    (r"H2_c1check_exc2_nov\.log", True, "exc2_nov", "excited zero 2, h 1e-11"),
    (r"(H2_c1check_exc2|I1079_h2_c1check_exc2)\.log", False, "exc2_clean", "excited zero 2, h 1e-11"),
]
print(f"{'stored log':78s} {'zero, h':26s} stored  rerun   rows")
for name, lines in stored.items():
    hit = None
    for rx, nov, rr, what in rules:
        if re.search(rx, name):
            hit = (nov, rr, what)
            break
    if hit is None:
        print(f"{name:78s} (no rerun mapped)")
        continue
    nov, rr, what = hit
    new = read(os.path.join(RUN, rr + ".log"))
    same = lines == new
    if same:
        rel = "identical"
    elif pattern(lines) == pattern(new):
        rel = "in/OUT identical, radii " + "/".join(f"{a}>{b}" for a, b in zip(radii(lines), radii(new)) if a != b)
    else:
        rel = "in/OUT differ"
    print(f"{name:78s} {what:26s} {verdict(lines):6s} {verdict(new):6s} {rel}")
