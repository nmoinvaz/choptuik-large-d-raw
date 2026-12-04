#!/usr/bin/env python3
"""List the stored outputs under solver/proof with where a command that makes each is written.
usage: list_outputs.py REPO > outputs.tsv"""
import fnmatch, os, re, subprocess, sys, json
REPO = sys.argv[1]
PROOF = os.path.join(REPO, "solver", "proof")
sys.path.insert(0, PROOF)
import step5_inventory as I

def git(*a):
    return subprocess.check_output(["git", "-C", REPO, *a], text=True)

files = [f[len("solver/proof/"):] for f in git("ls-files", "solver/proof").split() if f.startswith("solver/proof/")]
DATA = re.compile(r"\.(json|log|out|npz|txt|csv|tsv)$")
cand = [f for f in files if DATA.search(f) and not f.startswith("review") and not f.startswith("capd_check/")]
caps = [f for f in files if f.startswith("capd_check/") and DATA.search(f)]
rev = [f for f in files if f.startswith("review") and DATA.search(f)]
outs = I.outputs(None)
steplog = {}
for s in I.STEPS:
    steplog[s["id"]] = s
notreg = I.NOT_REGEN
def notregen_reason(f):
    for g, r in notreg.items():
        if fnmatch.fnmatch(f, g):
            return r
    return None
# text corpus: md, sh, py of the repo (tracked), for the filename search
texts = {}
for f in git("ls-files").split():
    if f.endswith((".md", ".sh", ".py")) and f.startswith(("proof/", "notes/", "solver/proof/", "README.md", "b8", "AGENTS.md")):
        try:
            texts[f] = open(os.path.join(REPO, f), errors="replace").read().splitlines()
        except OSError:
            pass
def mentions(name):
    hits = []
    for f, lines in texts.items():
        if f.startswith("notes/ISSUE"):
            continue
        for i, l in enumerate(lines):
            if name in l:
                hits.append((f, i + 1, l.strip()))
    return hits
print("\t".join(["file", "bytes", "inventory", "command_line", "doc"]))
for f in cand + caps:
    if f in outs:
        inv = "output of " + outs[f]
    elif notregen_reason(f):
        inv = "not regenerated: " + notregen_reason(f)[:80]
    else:
        inv = "no"
    base = os.path.basename(f)
    hs = [h for h in mentions(base) if re.search(r"python3?|\{PY\}|\$PY|bash |> |>> |--out|--json|--log|tee ", h[2])]
    cmd, doc = "", ""
    if hs:
        # prefer a line that writes the file
        w = [h for h in hs if re.search(r"(--out|--json|--log|--save[^ ]*|>>?|tee)[ =]*\S*" + re.escape(base), h[2])]
        h = (w or hs)[0]
        cmd, doc = h[2][:260], f"{h[0]}:{h[1]}"
    print("\t".join([f, str(os.path.getsize(os.path.join(PROOF, f))), inv, cmd.replace("\t", " "), doc]))
sys.stderr.write(f"candidates {len(cand)}, capd {len(caps)}, review {len(rev)}\n")
with open(os.path.join(os.path.dirname(sys.argv[0]), "review_files.txt"), "w") as fh:
    fh.write("\n".join(rev) + "\n")
