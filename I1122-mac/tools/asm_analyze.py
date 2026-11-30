#!/usr/bin/env python3
"""Out-of-line calls and function sizes in the asm of one probe build (#1122).

    python3 asm_analyze.py DIR OUT.json [--selftest]

DIR holds the build's .s files (x86-64 AT&T or aarch64 Mach-O/ELF). Functions are `label:` followed by `.cfi_startproc`
up to `.cfi_endproc`. Per function: instruction count, direct call/tail-call targets, the vector registers it uses
(zmm, ymm). A call target is classed by its demangled path:
  lane  = `core::core_arch::...` (an intrinsic that did not inline: a lane operation left as a call);
  arith = `multidouble::{dd,qd,od,dv,qv,ov,dual,jet,exact,dw,field,explog,trig}::...` (dd/qd/od arithmetic left as a call);
  md    = other `multidouble::` (series entry points, linalg, simd) listed by name.
Per probe (`probe_*` symbols): the closure of functions reachable by direct calls, with its totals. Whole lib:
the same totals over every function of the multidouble crate's .s file.
"""
import collections
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
CFI_S, CFI_E = ".cfi_startproc", ".cfi_endproc"
LANE = re.compile(r"^core::core_arch::")
ARITH = re.compile(r"multidouble::(dd|qd|od|dv|qv|ov|dual|jet|exact|dw|field|explog|trig)::")
MD = re.compile(r"multidouble::")


def demangle(name):
    name = name.strip('"')
    if name.startswith("__ZN"):
        name = name[1:]
    if not (name.startswith("_ZN") and name.endswith("E")):
        return name
    i, parts = 3, []
    while i < len(name) - 1:
        j = i
        while j < len(name) and name[j].isdigit():
            j += 1
        if j == i:
            break
        n = int(name[i:j])
        parts.append(name[j:j + n])
        i = j + n
    if parts and re.fullmatch(r"h[0-9a-f]{16}", parts[-1]):
        parts.pop()
    out = []
    for p in parts:
        if p.startswith("_$"):
            p = p[1:]
        p = (p.replace("$LT$", "<").replace("$GT$", ">").replace("$C$", ",").replace("$u20$", " ")
             .replace("$RF$", "&").replace("$LP$", "(").replace("$RP$", ")").replace("$BP$", "*")
             .replace("$u5b$", "[").replace("$u5d$", "]").replace("$u7b$", "{").replace("$u7d$", "}")
             .replace("..", "::"))
        out.append(p)
    return "::".join(out)


CALL = re.compile(r"^\t(?:call[qlw]?|bl|b|jmp[qlw]?)\s+([^\s,#;*]+)")
INSTR = re.compile(r"^\t([a-z][a-z0-9.]*)\b")


def parse(path):
    funcs = {}
    cur = None
    label = None
    for line in open(path, errors="replace"):
        s = line.rstrip("\n")
        if s.startswith("\t"):
            t = s.strip()
            if t == CFI_S:
                cur = {"name": label, "insts": 0, "calls": [], "ymm": False, "zmm": False}
                continue
            if t == CFI_E:
                if cur and cur["name"]:
                    funcs[cur["name"]] = cur
                cur = None
                continue
            if cur is None or t.startswith(".") or t.startswith("#") or t.startswith(";"):
                continue
            if not INSTR.match(s):
                continue
            cur["insts"] += 1
            if "%ymm" in s:
                cur["ymm"] = True
            if "%zmm" in s:
                cur["zmm"] = True
            m = CALL.match(s)
            if m:
                tgt = m.group(1)
                mnem = INSTR.match(s).group(1)
                local = tgt.startswith(".L") or tgt.startswith("LBB") or tgt.startswith("Lfunc") or tgt.startswith("LJTI") \
                    or tgt.startswith("lJTI") or tgt.startswith("LCPI") or tgt.startswith("lCPI")
                is_branch = mnem in ("b",) or mnem.startswith("jmp")
                if local:
                    continue
                if tgt.endswith("@PLT"):
                    tgt = tgt[:-4]
                if is_branch and not (tgt.startswith("_ZN") or tgt.startswith("__ZN") or tgt.startswith("probe_")
                                      or tgt.startswith("_probe_")):
                    continue
                cur["calls"].append(tgt)
        else:
            m = re.match(r'^("?[^\s:"]+"?):', s)
            if m and not s.startswith("."):
                label = m.group(1).strip('"')
    return funcs


def klass(sym):
    d = demangle(sym)
    if LANE.search(d):
        return "lane", d
    if ARITH.search(d):
        return "arith", d
    if MD.search(d):
        return "md", d
    return "ext", d


def totals(names, F):
    t = dict(functions=len(names), insts=0, lane=0, arith=0, md=0, ymm_funcs=0, zmm_funcs=0, max_ymm=0, max_zmm=0,
             max_insts=0)
    lane, arith, md = collections.Counter(), collections.Counter(), collections.Counter()
    for n in names:
        f = F[n]
        t["insts"] += f["insts"]
        t["max_insts"] = max(t["max_insts"], f["insts"])
        if f["ymm"]:
            t["ymm_funcs"] += 1
            t["max_ymm"] = max(t["max_ymm"], f["insts"])
        if f["zmm"]:
            t["zmm_funcs"] += 1
            t["max_zmm"] = max(t["max_zmm"], f["insts"])
        for c in f["calls"]:
            k, d = klass(c)
            if k == "lane":
                t["lane"] += 1
                lane[d] += 1
            elif k == "arith":
                t["arith"] += 1
                arith[d] += 1
            elif k == "md":
                t["md"] += 1
                md[d] += 1
    t["lane_by_target"] = lane.most_common(12)
    t["arith_by_target"] = arith.most_common(12)
    t["md_by_target"] = md.most_common(12)
    return t


def analyze(d):
    F, lib = {}, set()
    newest = {}
    for p in glob.glob(os.path.join(d, "*.s")):  # a rebuild leaves the earlier .s of a crate: take the newest per crate
        k = os.path.basename(p).rsplit("-", 1)[0]
        if k not in newest or os.path.getmtime(p) > os.path.getmtime(newest[k]):
            newest[k] = p
    for p in sorted(newest.values()):
        fs = parse(p)
        F.update(fs)
        if os.path.basename(p).startswith("multidouble-"):
            lib |= set(fs)
    roots = sorted(n for n in F if n.lstrip("_").startswith("probe_"))
    out = {"probes": {}, "lib": totals(sorted(lib), F), "all": totals(sorted(F), F)}
    for r in roots:
        seen, st = set(), [r]
        while st:
            n = st.pop()
            if n in seen or n not in F:
                continue
            seen.add(n)
            st.extend(F[n]["calls"])
        t = totals(sorted(seen), F)
        t["root_insts"] = F[r]["insts"]
        t["largest"] = sorted(((demangle(n)[-70:], F[n]["insts"], "zmm" if F[n]["zmm"] else "ymm" if F[n]["ymm"] else "")
                               for n in seen), key=lambda x: -x[1])[:6]
        out["probes"][r.lstrip("_")] = t
    return out


def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    open(os.path.join(d, "multidouble-x.s"), "w").write(
        "\t.text\n_ZN11multidouble2qv4kern17h0123456789abcdefE:\n\t.cfi_startproc\n\tvaddpd\t%ymm0, %ymm1, %ymm2\n"
        "\tcallq\t_ZN4core9core_arch3x863avx12_mm256_add_pd17h0123456789abcdefE\n"
        "\tcallq\t_ZN11multidouble2qv2QV3add17h0123456789abcdefE\n\tretq\n\t.cfi_endproc\n"
        "probe_t:\n\t.cfi_startproc\n\tcallq\t_ZN11multidouble2qv4kern17h0123456789abcdefE\n\tretq\n\t.cfi_endproc\n")
    r = analyze(d)
    p = r["probes"]["probe_t"]
    ok = p["lane"] == 1 and p["arith"] == 2 and p["ymm_funcs"] == 1 and p["functions"] == 2
    print("selftest", "OK" if ok else "BAD", {k: p[k] for k in ("functions", "insts", "lane", "arith", "ymm_funcs")})
    return 0 if ok else 1


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    r = analyze(sys.argv[1])
    json.dump(r, open(sys.argv[2], "w"), indent=1)
    print(f"lib: {r['lib']['functions']} functions, {r['lib']['insts']} insts, lane {r['lib']['lane']}, arith {r['lib']['arith']}")
    for k, p in r["probes"].items():
        print(f"{k:24s} funcs {p['functions']:4d} insts {p['insts']:7d} lane {p['lane']:5d} arith {p['arith']:5d} "
              f"ymm_f {p['ymm_funcs']:3d} max_ymm {p['max_ymm']:6d} max {p['max_insts']:6d}")
