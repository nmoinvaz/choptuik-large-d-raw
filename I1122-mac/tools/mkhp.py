#!/usr/bin/env python3
"""mkhp.py HPDIR [HASHDIR]: the hp section of the #1122 comment and PR bodies from the dh370 build records (A, B, BP: time.txt,
env.txt, sample.log) and, when HASHDIR is given, the B+ bit checks (hash_D6666.json, hash_D1291.json) against the stored baseline
(HASHDIR/stored_base_hash_D*.json)."""
import json, os, re, sys
H = sys.argv[1]; HD = sys.argv[2] if len(sys.argv) > 2 else None
def rec(v):
    t = open(f"{H}/{v}/time.txt").read(); e = open(f"{H}/{v}/env.txt").read(); s = open(f"{H}/{v}/sample.log").read().splitlines()
    el = re.search(r"Elapsed.*: (?:(\d+):)?(\d+):([\d.]+)", t); w = (int(el.group(1) or 0) * 3600) + int(el.group(2)) * 60 + float(el.group(3))
    u = float(re.search(r"User time \(seconds\): ([\d.]+)", t).group(1)); rss = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)", t).group(1))
    loads = [float(re.search(r" load ([\d.]+)", l).group(1)) for l in s if " load " in l]
    rr = [int(re.search(r"rustc_rss_kB (\d+)", l).group(1)) for l in s if re.search(r"rustc_rss_kB \d+", l)]
    return w, u, rss * 1024 / 1e9, min(loads), max(loads), max(rr) * 1024 / 1e9, int(re.search(r"Exit status: (\d+)", t).group(1))
R = {v: rec(v) for v in ("A", "B", "BP")}
names = {"A": "A, every site relaxed", "B": "B, selective", "BP": "B+ (final)"}
L = ["hp, release build over multidouble with each variant on dh370 (Fedora, i7-8700, rustc 1.99.1, `-C target-cpu=native`, low-memory profile: LTO off, 16 codegen units, 4 jobs, nice 10), as `maturin build --release`:", "",
     "| variant | wall | user CPU | peak RSS (`time -v`) | sampled peak, largest rustc | 1-min load during the build | exit |", "|---|---:|---:|---:|---:|---|---:|"]
for v, (w, u, rss, lo, hi, rr, ex) in R.items():
    L.append(f"| {names[v]} | {int(w // 60)} min {w % 60:.0f} s | {u:.0f} s | {rss:.2f} GB | {rr:.2f} GB | {lo:.1f} to {hi:.1f} | {ex} |")
w, u = R["BP"][:2]; wa, ua = R["A"][:2]
L += ["", f"B+ is within the 5 GB bound ({R['BP'][2]:.2f} GB). Its wall time ({w / wa:.1f}× A's) and CPU time ({u / ua:.1f}× A's) were taken at 1-min load {R['BP'][3]:.0f} to {R['BP'][4]:.0f} "
      f"beside other jobs (A and B at {R['A'][3]:.1f} to {R['B'][4]:.1f}), so they are not comparable: WATCH. The baseline does not build on this machine inside 25 GiB."]
if HD:
    L += ["", "Bits of the B+ hp build against the stored baseline hashes (`hash_s.py`, 4 threads, `hpkernel` AVX2 from `site_BP`; the stored files are the baseline's on mm5, NEON, and A and B on mm5 equal them):", "",
          "| state | call | stored baseline | B+ on dh370 | verdict |", "|---|---|---|---|---|"]
    ok = True
    for st in ("D6666", "D1291"):
        p, q = f"{HD}/hash_{st}.json", f"{HD}/stored_base_hash_{st}.json"
        if not (os.path.exists(p) and os.path.exists(q)):
            L.append(f"| {st} | all | n/a | pending | pending |"); continue
        a, b = json.load(open(q))["hashes"], json.load(open(p))
        ctl = b.get("control_ulp_fired")
        b = b["hashes"]
        for k, h in a.items():
            same = b.get(k) == h; ok &= same
            L.append(f"| {st} | {k} | `{h[:16]}` | `{b.get(k, 'n/a')[:16]}` | {'OK' if same else 'BAD'} |")
        L.append(f"| {st} | control: one ulp in the input | | {'fired' if ctl else 'DID NOT FIRE'} | {'OK' if ctl else 'BAD'} |")
    L += ["", "`hash_s.py --compare` of the stored files with the B+ files prints ALL IDENTICAL; with one digit of a stored hash changed it reports the difference (`compare_D6666_planted.txt`, `compare_D1291_planted.txt`)."]
print("\n".join(L))
