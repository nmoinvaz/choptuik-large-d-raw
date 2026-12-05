#!/usr/bin/env python3
"""The D of a table row, read the way its Delta was solved (#1224).

A Delta of hp/data/delta_all.csv and the tables beside it is the value at one of two D's, by how the row was made:
  double   the D string is repr() of the double the solver ran at: hp/scan_hp.py rounds Dn to 6 decimals as a float, and the pinned and quad-double
           states hold a float D. Then float(D) is the abscissa. The decimal of the string is off from it by up to half an ulp (7e-15 at D 64-128),
           which moves Delta by up to 5e-17 (dd, D 8-67) and 1.2e-17 (qd, kf21). Tested: qd and kf21 rows lie on a smooth curve to 4e-24 and 1e-27
           at float(D), and scatter at 1e-17 at the decimal.
  decimal  the solver ran at mp.mpf(D string) (D_str): the direct rows from D 216 and the ladder_fit rows (the fit evaluated at the string), the chain.
           float(D) is then off by up to half an ulp (1.4e-14 at D 128-256), which moves Delta by up to 4e-18 against err 1e-21 to 1e-25
           (#1218: z up to 1.1e4; the fits' chi2/dof 2e5-3e6 at float(D), 0.03-0.05 at the decimal).
key() returns the abscissa a reader must use. A DX is a float that keeps its string: it hashes and compares as the double, so dict keys and filters
work as before, and exact(D) returns the decimal as an mpf. EXACT_D_POLICY: "kind" (default) by family, "float" always the double (the reading
before #1224), "exact" always the decimal (an experiment: it is wrong for the double rows).
"""
import os

import mpmath as mp

POLICY = os.environ.get("EXACT_D_POLICY", "kind")
DECIMAL_KINDS = {"direct", "ladder_fit", "ladder", "chain_fit", "chain", "series"}        # row kinds solved or evaluated at the decimal
DECIMAL_TABLES = {"ladder_fit_band.csv", "delta_series.csv"}


class DX(float):
    def __new__(cls, s):
        o = float.__new__(cls, float(s))
        o.s = str(s).strip()
        return o

    @property
    def x(self):
        return mp.mpf(self.s)


def key(s, kind=None, table=None):
    """the D of a row as a dict key and abscissa: a DX for rows solved at the decimal, else the double"""
    if POLICY == "float":
        return float(s)
    if POLICY == "exact" or kind in DECIMAL_KINDS or table in DECIMAL_TABLES:
        return DX(s)
    return float(s)


def exact(D):
    """D as an mpf at the working precision: the decimal of a DX, the double of anything else"""
    return D.x if isinstance(D, DX) else mp.mpf(D)


def exact_arb(D):
    """D as an arb at the context precision: the decimal of a DX, the double of anything else"""
    from flint import arb
    return arb(D.s) if isinstance(D, DX) else arb(float(D))
