#!/usr/bin/env python3
"""Make a variant of multidouble's src from a rule file: every `#[inline(always)]` becomes `#[inline]` except the sites a
rule keeps (the 7 doc lines that name the attribute are never touched).

    python3 make_variant.py TREE RULES.json

TREE is a git worktree of release/5.1 (or main); its src/ is reset with `git checkout -- src`, then rewritten.
Rules (JSON): keep_files [file.rs...]  keep_closures bool  keep_names [fn name...] (any file)
              keep_fn [[file.rs, fn name]...]  keep_impl_fn [[file.rs, impl-header substring, fn name]...]  relax_fn [[file.rs, fn]...] (wins)
"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sites as S

tree, rules = sys.argv[1], json.load(open(sys.argv[2]))
subprocess.check_call(["git", "-C", tree, "checkout", "-q", "--", "src"])
kf = set(rules.get("keep_files", []))
kn = set(rules.get("keep_names", []))
kfn = {tuple(x) for x in rules.get("keep_fn", [])}
kif = [tuple(x) for x in rules.get("keep_impl_fn", [])]
rfn = {tuple(x) for x in rules.get("relax_fn", [])}
kc = rules.get("keep_closures", False)
sites = S.sites(os.path.join(tree, "src"))
edits, kept, relaxed = {}, 0, 0
for rel, line, kind, impl, name in sites:
    if kind == "doc":
        continue
    keep = (rel in kf or (kind == "closure" and kc) or (kind != "closure" and (name in kn or (rel, name) in kfn))
            or any(rel == f and sub in impl and name == n for f, sub, n in kif))
    if (rel, name) in rfn:
        keep = False
    if keep:
        kept += 1
    else:
        relaxed += 1
        edits.setdefault(rel, []).append(line)
for rel, lines in edits.items():
    p = os.path.join(tree, "src", rel)
    L = open(p).read().split("\n")
    for ln in lines:
        assert "#[inline(always)]" in L[ln - 1], (rel, ln)
        L[ln - 1] = L[ln - 1].replace("#[inline(always)]", "#[inline]", 1)
    open(p, "w").write("\n".join(L))
print(f"kept {kept}, relaxed {relaxed}, doc lines untouched {sum(1 for s in sites if s[2] == 'doc')}")
