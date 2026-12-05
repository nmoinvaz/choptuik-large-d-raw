#!/usr/bin/env python3
"""run_err.py CMD DATA [sing_types args]: sing_types.py's command CMD with the qd rows' sigma set to their err alone
(state D of PLAN.md); run from hp/"""
import sys

sys.path.insert(0, ".")
import sing_core as S                                                                        # noqa: E402

sigma_eff = S.sigma_eff
S.sigma_eff = lambda p: p["sigma"] if p["kind"] == "qd" else sigma_eff(p)
import sing_types as T                                                                       # noqa: E402

getattr(T, "cmd_" + sys.argv[1])()
