#!/usr/bin/env python3
"""Per-branch evidence for #1071's merge pass.  Read-only on the repository.

usage: collect.py REPO MAINREF OUT.json [--branches FILE] [--only BRANCH ...]

For each branch with a commit whose patch is not in MAINREF (git cherry '+'):
  - the '+' commits (hash, date, subject, files, #issues named)
  - per touched file at the branch tip: the lines the branch added over the merge base
    (multiset difference of stripped lines, len >= MINLEN) and how many of them
    main has in the same file, in the file's rename target, or anywhere in main.
The line test is a content test, not a patch test: a patch rebased with edits matches.
"""
import sys, os, re, json, subprocess, collections, hashlib, argparse

MINLEN = 16


def git(repo, *args, check=True):
    r = subprocess.run(["git", "-c", "core.quotepath=off", "-C", repo, *args],
                       capture_output=True)
    if check and r.returncode:
        raise RuntimeError(f"git {args}: {r.stderr.decode()[:300]}")
    return r.stdout.decode("utf-8", "replace")


class Batch:
    """git cat-file --batch: one process, many blobs."""
    def __init__(self, repo):
        self.p = subprocess.Popen(["git", "-C", repo, "cat-file", "--batch"],
                                  stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def get(self, spec):
        self.p.stdin.write(spec.encode() + b"\n")
        self.p.stdin.flush()
        hdr = self.p.stdout.readline().decode().split()
        if len(hdr) < 3 or hdr[1] in ("missing", "ambiguous"):
            return None, None
        sha, typ, size = hdr[0], hdr[1], int(hdr[2])
        data = self.p.stdout.read(size)
        self.p.stdout.read(1)
        return sha, (data if typ == "blob" else None)

    def close(self):
        self.p.stdin.close()
        self.p.wait()


SH = 7


def shingles(b):
    toks = b.decode("utf-8", "replace").split()
    th = [hash(t) for t in toks]
    return {hash(tuple(th[i:i + SH])) for i in range(len(th) - SH + 1)}


def is_binary(b):
    return b"\x00" in b[:8000]


def sig_lines(b):
    out = []
    for ln in b.decode("utf-8", "replace").splitlines():
        s = ln.strip()
        if len(s) >= MINLEN:
            out.append(s)
    return out


def build_main_index(repo, mainref):
    """line -> first file index; also the file list."""
    ents = git(repo, "ls-tree", "-r", "-z", mainref).split("\0")
    files, idx = [], {}
    gsh = set()
    bt = Batch(repo)
    for e in ents:
        if not e:
            continue
        meta, path = e.split("\t", 1)
        mode, typ, sha = meta.split()
        if typ != "blob":
            continue
        _, data = bt.get(sha)
        if data is None or is_binary(data):
            continue
        fi = len(files)
        files.append(path)
        for s in set(sig_lines(data)):
            idx.setdefault(hash(s), fi)
        if len(data) <= 400_000:
            gsh |= shingles(data)
    bt.close()
    return files, idx, gsh


def parse_commits(repo, hashes):
    if not hashes:
        return []
    out = git(repo, "log", "--no-walk=unsorted", "--name-status", "-M",
              "--format=%x1d%H%x1f%cI%x1f%s%x1f%b%x1e", *hashes)
    commits = []
    for chunk in out.split("\x1d"):
        if not chunk.strip():
            continue
        head, _, rest = chunk.partition("\x1e")
        h, d, s, b = head.split("\x1f", 3)
        files = []
        for ln in rest.splitlines():
            if not ln.strip():
                continue
            parts = ln.split("\t")
            st = parts[0]
            if st.startswith("R") or st.startswith("C"):
                files.append((st[0], parts[2], parts[1]))
            else:
                files.append((st[0], parts[1], None))
        iss = sorted({int(x) for x in re.findall(r"#(\d{1,4})\b", s + "\n" + b)})
        commits.append(dict(hash=h, date=d, subject=s, body=b.strip(), files=files, issues=iss))
    return commits


def rename_map(repo, mb, mainref, cache):
    if mb in cache:
        return cache[mb]
    out = git(repo, "diff", "--name-status", "-M50%", "--diff-filter=R", mb, mainref)
    m = {}
    for ln in out.splitlines():
        parts = ln.split("\t")
        if len(parts) == 3:
            m[parts[1]] = parts[2]
    cache[mb] = m
    return m


def analyse(repo, mainref, branch, files_main, idx, gsh, bt, rcache):
    cherry = git(repo, "cherry", mainref, branch).splitlines()
    plus = [l.split()[1] for l in cherry if l.startswith("+")]
    minus = [l.split()[1] for l in cherry if l.startswith("-")]
    commits = parse_commits(repo, plus)
    mb = git(repo, "merge-base", mainref, branch).strip()
    behind = int(git(repo, "rev-list", "--count", f"{mb}..{mainref}").strip())
    ahead = int(git(repo, "rev-list", "--count", f"{mainref}..{branch}").strip())
    rmap = rename_map(repo, mb, mainref, rcache)

    touched = collections.OrderedDict()   # path -> set of statuses
    for c in commits:
        for st, p, old in c["files"]:
            touched.setdefault(p, set()).add(st)
    perfile = {}
    for p, sts in touched.items():
        rec = dict(statuses=sorted(sts))
        shaB, B = bt.get(f"{branch}:{p}")
        if shaB is None:
            rec.update(kind="absent_at_tip")      # deleted (or reverted) on the branch
            perfile[p] = rec
            continue
        shaM, M = bt.get(f"{mainref}:{p}")
        rec["same_blob_as_main"] = (shaB == shaM)
        shaMB, MBd = bt.get(f"{mb}:{p}")
        rec["new_over_mb"] = shaMB is None
        rec["same_as_mb"] = (shaB == shaMB)
        rec["size"] = len(B)
        if shaB == shaM:
            rec.update(kind="identical")
            perfile[p] = rec
            continue
        if is_binary(B):
            rec.update(kind="binary_differs", main_has_path=shaM is not None)
            perfile[p] = rec
            continue
        added = collections.Counter(sig_lines(B))
        if MBd is not None and not is_binary(MBd):
            added.subtract(collections.Counter(sig_lines(MBd)))
        added = {l for l, n in added.items() if n > 0}
        # main's version: same path, else rename target
        target = p
        mset = None
        Mtxt = None
        if M is not None:
            mset = set(sig_lines(M))
            Mtxt = M
        elif p in rmap:
            target = rmap[p]
            _, M2 = bt.get(f"{mainref}:{target}")
            if M2 is not None:
                mset = set(sig_lines(M2))
                Mtxt = M2
        n = len(added)
        if n == 0:
            rec.update(kind="no_added_lines", main_has_path=shaM is not None)
            perfile[p] = rec
            continue
        in_same = [l for l in added if mset is not None and l in mset]
        miss = [l for l in added if l not in (mset or ())]
        anywhere = [l for l in miss if hash(l) in idx]
        far = collections.Counter(files_main[idx[hash(l)]] for l in anywhere)
        really_missing = [l for l in miss if hash(l) not in idx]
        shB = shingles(B)
        if MBd is not None and not is_binary(MBd):
            shB -= shingles(MBd)
        shM = shingles(Mtxt) if Mtxt is not None else set()
        rec.update(n_sh=len(shB), n_sh_same=len(shB & shM), n_sh_global=len(shB & gsh),
                   n_sh_either=len(shB & (shM | gsh)))
        rec.update(kind="text", target=target, main_has_path=mset is not None,
                   n_added=n, n_same_path=len(in_same), n_elsewhere=len(anywhere),
                   n_missing=len(really_missing),
                   elsewhere_files=far.most_common(3),
                   missing_sample=sorted(really_missing, key=len, reverse=True)[:6])
        perfile[p] = rec
    return dict(branch=branch, mb=mb, mb_behind=behind, ahead=ahead, n_plus=len(plus),
                n_minus=len(minus), commits=commits, files=perfile)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo")
    ap.add_argument("mainref")
    ap.add_argument("out")
    ap.add_argument("--branches")
    ap.add_argument("--only", nargs="*")
    a = ap.parse_args()
    if a.only:
        branches = a.only
    else:
        branches = [l.strip() for l in open(a.branches) if l.strip()]
    sys.stderr.write("indexing main...\n")
    files_main, idx, gsh = build_main_index(a.repo, a.mainref)
    sys.stderr.write(f"main: {len(files_main)} text files, {len(idx)} distinct lines, {len(gsh)} shingles\n")
    bt = Batch(a.repo)
    rcache = {}
    res = {}
    if os.path.exists(a.out) and not a.only:
        res = json.load(open(a.out))
    for i, b in enumerate(branches):
        if b in res:
            continue
        try:
            res[b] = analyse(a.repo, a.mainref, b, files_main, idx, gsh, bt, rcache)
        except Exception as e:      # keep going; the failure is recorded
            res[b] = dict(branch=b, error=str(e))
        sys.stderr.write(f"[{i+1}/{len(branches)}] {b}\n")
        if (i + 1) % 10 == 0 or i + 1 == len(branches):
            json.dump(res, open(a.out, "w"), indent=1)
    json.dump(res, open(a.out, "w"), indent=1)
    bt.close()


if __name__ == "__main__":
    main()
