#!/usr/bin/env python3
"""#1121 (b): turn eu-stack samples (stack_sampler.sh, demangled) into shares by function.

    python3 prof_stacks.py SAMPLES [SAMPLES ...] [--top 25]

Each sample lists every thread's frames, leaf first. A thread is idle when its leaf frames are a wait (futex, condvar, yield,
rayon's work search, OpenBLAS's pool); otherwise it is running. A running thread counts under 'mullow' when a frame is
multidouble::series::mullow (the relaxed product's entry), else 'outside'. For both the table gives the leaf function and the
innermost named owner (the nearest frame of _hpkernel, multishoot or multidouble that is not a lane or SIMD helper).
"""
import collections
import gzip
import re
import sys

FRAME = re.compile(r"^#(\d+)\s+0x[0-9a-f]+\s+(.*)$")
HASH = re.compile(r"\[[0-9a-f]{12,16}\]")


def strip_generics(s):
    """Drop generic argument lists; keep the Type of a qualified path <Type as Trait>."""
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c == "<":
            # find the matching '>' (skipping '->')
            depth, j = 1, i + 1
            while j < n and depth:
                if s[j] == "<":
                    depth += 1
                elif s[j] == ">" and s[j - 1] != "-":
                    depth -= 1
                j += 1
            inner = s[i + 1:j - 1]
            prev = out[-1] if out else ""
            if prev and (prev[-1].isalnum() or prev[-1] in "_:}") and not "".join(out).endswith("::<<"):
                # generic arguments after a path segment: dropped ('::<' too)
                if "".join(out).endswith("::"):
                    out.pop()
                    out.pop()
            else:
                # qualified path <Type as Trait>: keep Type, or the whole <Type>
                k = find_as(inner)
                out.append(strip_generics(inner[:k] if k >= 0 else inner))
            i = j
        else:
            out.append(c)
            i += 1
    return "".join(out)


def find_as(inner):
    depth = 0
    for k, ch in enumerate(inner):
        if ch == "<":
            depth += 1
        elif ch == ">" and inner[k - 1:k] != "-":
            depth -= 1
        elif depth == 0 and inner.startswith(" as ", k):
            return k
    return -1


def short(name):
    s = HASH.sub("", name)
    s = strip_generics(s)
    s = re.sub(r"\{closure#\d+\}", "{closure}", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


IDLE = ("futex", "syscall", "pthread_cond", "sched_yield", "yield_now", "wait_until_cold", "no_work_found", "blas_thread_server",
        "nanosleep", "usleep", "Sleep::", "wait_and_reset", "park", "__GI_", "epoll", "poll")
HELPER = re.compile(r"(::simd::|::lane32|::v8|::ov::|::dv::|::qv::|::Fl|::field::|core::|alloc::|std::|rayon|::ops::|::iter::|::slice)")
OWNER = ("_hpkernel", "multishoot", "multidouble")


def samples(path):
    op = gzip.open if path.endswith(".gz") else open
    cur = None
    with op(path, "rt", errors="replace") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("## "):
                if cur is not None:
                    yield cur
                cur = []
            elif line.startswith("TID "):
                cur.append([])
            else:
                m = FRAME.match(line)
                if m and cur:
                    cur[-1].append(short(m.group(2)))
    if cur is not None:
        yield cur


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    top = 25
    if "--top" in sys.argv:
        top = int(sys.argv[sys.argv.index("--top") + 1])
        args = [a for a in args if a != str(top)]
    tot = idle = 0
    cat = collections.Counter()
    leaf = {"mullow": collections.Counter(), "outside": collections.Counter()}
    owner = {"mullow": collections.Counter(), "outside": collections.Counter()}
    nsamp = 0
    for p in args:
        for smp in samples(p):
            nsamp += 1
            for fr in smp:
                if not fr or len(fr) < 3 and not any(x for x in fr):
                    continue
                tot += 1
                if any(any(w in x for w in IDLE) for x in fr[:3]) or fr[0].startswith("_start"):
                    idle += 1
                    continue
                k = "mullow" if any("series::mullow" in x for x in fr) else "outside"
                cat[k] += 1
                leaf[k][fr[0]] += 1
                o = next((x for x in fr if x.split("::")[0].lstrip("_") in [y.lstrip("_") for y in OWNER] and not HELPER.search(x)), "?")
                owner[k][o] += 1
    run = tot - idle
    print(f"samples {nsamp}, thread-samples {tot}, idle {idle} ({100 * idle / max(tot, 1):.1f}%), running {run}")
    for k in ("mullow", "outside"):
        print(f"\n{k}: {cat[k]} ({100 * cat[k] / max(run, 1):.1f}% of running)\n")
        for title, c in (("leaf function", leaf[k]), ("innermost owner", owner[k])):
            print(f"| {title} | samples | share of running |\n|---|---|---|")
            for name, n in c.most_common(top):
                print(f"| `{name[:150]}` | {n} | {100 * n / max(run, 1):.1f}% |")
            print()


if __name__ == "__main__":
    main()
