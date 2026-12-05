#!/usr/bin/env python3
"""Compare the numbers a quoted note states with the numbers a logged run printed (#1212).

A quote q = "m × 10^e" or "m" (m with d digits after the point) has unit u = 10^(e - d).
MATCH iff round_half_even(p / u) * u == q for the printed value p. Otherwise DIFFER, with (p - q) / u.

Items (SPEC in spec.py): (id, quote, printed) where quote is a string as written in the note and printed is a string
as printed in the log. Use parse_table_row for a row pair.

    python3 compare.py                 compare every item, print the table, exit 1 on any DIFFER
    python3 compare.py --control       the control: each MATCHing quote altered by ±u must DIFFER; exit 1 on failure
"""
import re
import sys
from decimal import Decimal, ROUND_HALF_EVEN, getcontext

getcontext().prec = 80

SUP = {"⁻": "-", "−": "-", "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7",
       "⁸": "8", "⁹": "9", "–": "-", "−": "-"}
NUM = re.compile(r"([+-]?\d+(?:\.\d+)?)(?:\s*(?:×|x|\*)\s*10\^?([+-]?\d+)|[eE]([+-]?\d+))?")


def norm(s):
    s = s.replace("−", "-").replace("–", "-")
    # 10 followed by superscripts is a power of ten: 10¹ is 10^1, not 101
    s = re.sub(r"10([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)", lambda m: "10^" + "".join(SUP.get(c, c) for c in m.group(1)), s)
    s = "".join(SUP.get(c, c) for c in s)
    return s.replace("×", "×")


def parse(s):
    """first number in s: (Decimal value, unit Decimal, text)"""
    m = NUM.search(norm(s))
    if not m:
        raise ValueError(f"no number in {s!r}")
    mant, e1, e2 = m.group(1), m.group(2), m.group(3)
    e = int(e1 or e2 or 0)
    d = len(mant.split(".")[1]) if "." in mant else 0
    val = Decimal(mant).scaleb(e)
    unit = Decimal(1).scaleb(e - d)
    return val, unit, m.group(0)


def numbers(s):
    """all numbers in s, in order, as (value, unit, text)"""
    out = []
    for m in NUM.finditer(norm(s)):
        mant, e1, e2 = m.group(1), m.group(2), m.group(3)
        e = int(e1 or e2 or 0)
        d = len(mant.split(".")[1]) if "." in mant else 0
        out.append((Decimal(mant).scaleb(e), Decimal(1).scaleb(e - d), m.group(0)))
    return out


def judge(quote_val, unit, printed_val):
    """(MATCH?, (p - q) / u)"""
    k = ((printed_val - quote_val) / unit).to_integral_value(rounding=ROUND_HALF_EVEN)
    snapped = (printed_val / unit).to_integral_value(rounding=ROUND_HALF_EVEN) * unit
    ok = snapped == quote_val
    return ok, (printed_val - quote_val) / unit


def compare(quote_str, printed_str):
    qv, u, qt = parse(quote_str)
    pv, _, pt = parse(printed_str)
    ok, du = judge(qv, u, pv)
    return ok, du, qt, pt, u


def control_item(quote_str, printed_str):
    """(was MATCH, altered +u DIFFER, altered -u DIFFER)"""
    qv, u, _ = parse(quote_str)
    pv, _, _ = parse(printed_str)
    ok, _ = judge(qv, u, pv)
    if not ok:
        return False, None, None
    up, _ = judge(qv + u, u, pv)
    dn, _ = judge(qv - u, u, pv)
    return True, (not up), (not dn)


def run(spec):
    rows = []
    for item_id, quote, printed in spec:
        ok, du, qt, pt, u = compare(quote, printed)
        rows.append((item_id, qt, pt, "MATCH" if ok else "DIFFER", du, u))
    return rows


def main():
    sys.path.insert(0, ".")
    from spec import SPEC
    if "--control" in sys.argv:
        bad = []
        n = 0
        for item_id, quote, printed in SPEC:
            was, up_ok, dn_ok = control_item(quote, printed)
            if was:
                n += 1
                if not (up_ok and dn_ok):
                    bad.append((item_id, quote, printed, up_ok, dn_ok))
        print(f"control: {n} MATCHing quotes altered by ±1 in the last digit; {n - len(bad)} of {n} flagged in both directions")
        for b in bad:
            print("CONTROL FAIL", b)
        sys.exit(1 if bad else 0)
    rows = run(SPEC)
    nd = 0
    for item_id, qt, pt, verdict, du, u in rows:
        if verdict == "DIFFER":
            nd += 1
        print(f"{item_id}\t{qt}\t{pt}\t{verdict}\t{du:+.2f} u\tu={u}")
    print(f"{len(rows) - nd} of {len(rows)} MATCH, {nd} DIFFER")
    sys.exit(1 if nd else 0)


if __name__ == "__main__":
    main()
