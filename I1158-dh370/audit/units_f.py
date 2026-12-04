# Sixth batch: the entire_cert_omega logs, which hold the plain run, then one run per control, each followed by its
# exit code (the loops of P5_cert.md and P5_cert_review.md).
UNITS = []


def U(id, fam, cmd, outs, exp=0, limit=None):
    UNITS.append({"id": id, "fam": fam, "cmd": cmd, "outs": outs, "exp": exp, "limit": limit or 1800})


def chain(id, log, script, stage, muts, extra=()):
    run = f"$PY {script} {stage}"
    body = (f"( {run}; echo \"exit $?\"; for m in {' '.join(muts)}; do echo; echo \"=== mutate: $m\"; "
            f"{run} --mutate=$m; echo \"exit $?\"; done ) > {log} 2>&1; exit 0")
    U(id, "entire_cert", body, [(log, None, {"skip_first": True})] + list(extra))


chain("f_eco_real", "logs/entire_cert_omega_real.log", "entire_cert_omega.py", "real",
      "box tail homega holdout node node10 holdT coef".split(), ["logs/entire_cert_omega_real.json"])
chain("f_eco_planted", "logs/entire_cert_omega_planted.log", "entire_cert_omega.py", "planted",
      "box tail homega holdout node node10 holdT coef hermite node11".split(), ["logs/entire_cert_omega_planted.json"])
chain("f_eco_check_real", "logs/entire_cert_omega_check_real.log", "entire_cert_omega_check.py", "real",
      "box tail homega coef stated".split())
chain("f_eco_check_planted", "logs/entire_cert_omega_check_planted.log", "entire_cert_omega_check.py", "planted",
      "box tail homega coef hermite".split())
U("f_eco_probe", "entire_cert",
  "( $PY entire_cert_omega_probe.py; echo \"exit $?\" ) > logs/entire_cert_omega_probe.log 2>&1; exit 0",
  [("logs/entire_cert_omega_probe.log", None, {"skip_first": True, "subset": True})])
