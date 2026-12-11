"""C1 of ~/outac24/CRITERIA.md: kdv5_inner.py's Lambda and mu against the digits quoted in notes/HARMONY.md.

  python3 check_inner.py                    run the script (scratch cwd), check its output; exit 0 iff C1a-C1d hold
  python3 check_inner.py --mutate=c3        main ladder of (Q) with c = 3.03 instead of 3: must exit 1
  python3 check_inner.py --mutate=cubic     the coefficient of psi^3's right-hand side 2 -> 2.02: must exit 1
  python3 check_inner.py --selftest         the comparison on planted strings (one digit changed in the 41st place must fail)
The mutated copies are written next to this file (kdv5_inner_mut_<name>.py) with the json path redirected; the repository's
script is not touched.
"""
import os, re, subprocess, sys
from decimal import Decimal, localcontext, ROUND_HALF_EVEN

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.expanduser("~/wac24")
SCRIPT = os.path.join(REPO, "solver/harmony/stokes/kdv5_inner.py")
NOTES = os.path.join(REPO, "notes/HARMONY.md")


def quoted():
    t = open(NOTES, encoding="utf-8").read()
    lam = re.search(r"Λ = (−[0-9.]+)", t).group(1).replace("−", "-")
    mu = re.search(r"μ = ([0-9.]+) \(N = 500", t).group(1)
    return lam, mu


def sig_digits(s):
    return len(s.replace("-", "").replace(".", "").lstrip("0"))


def round_sig(val, nsig):
    with localcontext() as c:
        c.prec = 200
        d = Decimal(val)
        q = Decimal(1).scaleb(d.adjusted() - nsig + 1)
        return str(d.quantize(q, rounding=ROUND_HALF_EVEN))


def same_to_quoted(printed, quoted_str):
    """printed value rounded to the quoted number of significant digits equals the quoted string"""
    n = sig_digits(quoted_str)
    return round_sig(printed, n) == quoted_str, n


def parse(out):
    """-> {lab: (e500, e1000)} of the printed midpoints"""
    res = {}
    for lab in ("Q", "C"):
        m = re.search(r"\(%s\) N=500: \[?(-?[0-9.]+)[^\n]*\n\s+N=1000: \[?(-?[0-9.]+)" % lab, out)
        if m:
            res[lab] = (m.group(1), m.group(2))
    return res


def compare(res, lam_q, mu_q, verbose=True):
    ok = True
    for lab, name, q in (("Q", "Lambda", lam_q), ("C", "mu", mu_q)):
        if lab not in res:
            print(f"FAIL {name}: not printed"); ok = False; continue
        for N, v in zip((500, 1000), res[lab]):
            same, n = same_to_quoted(v, q)
            if verbose:
                print(f"{'ok  ' if same else 'FAIL'} {name} N={N}: printed {v[:n+3]}...  quoted {q} ({n} digits)")
            ok &= same
    return ok


def run_script(path, cwd):
    p = subprocess.run([sys.executable, "-I", path], cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def mutated(name):
    src = open(SCRIPT, encoding="utf-8").read()
    if name == "c3":
        new = src.replace("def quad_series(N, c=3):", "def quad_series(N, c=arb('3.03')):")
    elif name == "cubic":
        new = src.replace("+ 2 * cube_part", "+ arb('2.02') * cube_part")
    else:
        sys.exit("unknown mutation")
    assert new != src, "mutation did not apply"
    new = new.replace('open("../inner_constants.json", "w")', f'open("{HERE}/inner_constants_mut_{name}.json", "w")')
    path = os.path.join(HERE, f"kdv5_inner_mut_{name}.py")
    open(path, "w", encoding="utf-8").write(new)
    return path


def selftest():
    lam_q, mu_q = quoted()
    good = {"Q": (lam_q + "1887", lam_q + "1887"), "C": (mu_q + "1929", mu_q + "1929")}
    bad_digit = dict(good); bad_digit["C"] = (mu_q[:-1] + "2" + "1929", mu_q[:-1] + "2" + "1929")
    r1 = compare(good, lam_q, mu_q, verbose=False)
    r2 = compare(bad_digit, lam_q, mu_q, verbose=False)
    print(f"{'ok  ' if r1 else 'FAIL'} planted equal strings pass")
    print(f"{'ok  ' if not r2 else 'FAIL'} planted change in the last quoted digit fails")
    return r1 and not r2


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    mut = [a.split("=")[1] for a in sys.argv if a.startswith("--mutate=")]
    scratch = os.path.join(HERE, "run_inner")
    os.makedirs(scratch, exist_ok=True)
    path = mutated(mut[0]) if mut else SCRIPT
    code, out = run_script(path, scratch)
    print(out)
    print(f"kdv5_inner.py{' (mutated: ' + mut[0] + ')' if mut else ''} exit code {code}")
    lam_q, mu_q = quoted()
    ok = compare(parse(out), lam_q, mu_q)
    ok &= (code == 0)
    print("CHECK PASS" if ok else "CHECK FAIL")
    sys.exit(0 if ok else 1)
