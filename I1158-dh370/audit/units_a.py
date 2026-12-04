# First batch: b3, b5, b7 and the single-script outputs. cmd runs in the unit's copy of solver/proof; $PY is the interpreter.
UNITS = []


def U(id, fam, cmd, outs, exp=0, limit=None, est=None):
    UNITS.append({"id": id, "fam": fam, "cmd": cmd, "outs": outs, "exp": exp, "limit": limit or 1800, "est": est})


def wrapped(cmd, log):
    """The stored b5 logs end with `exit N`: stdout and stderr, then the exit code."""
    return f"$PY {cmd} > {log} 2>&1; echo \"exit $?\" >> {log}"


# b3 -------------------------------------------------------------------------------------------------------------
QUICK = ["b3_crosscheck_m1", "b3_crosscheck_m1_mut_omega_S", "b3_crosscheck_M", "b3_crosscheck_M_mut_scale_G",
         "b3_gevrey_certificate_rho0.75", "b3_gevrey_certificate_rho1.05", "b3_gevrey_certificate_lc_rho1.05",
         "b3_gevrey_certificate_mutate_m0", "b3_old_check_controls"]
for n in QUICK:
    U("b3q_" + n[3:], "b3", f"$PY b3_checks_all.py --only={n} > drv.log 2>&1; exit 0",
      [n + ".log", ("drv.log", "b3_checks_all.log", {"subset": True})])
U("b3_strip_M1", "b3", "$PY b3_checks_all.py --only=b3_strip_check_M1,b3_strip_check_planted_1.3,b3_strip_check_planted_2.2 > drv.log 2>&1; exit 0",
  ["b3_strip_check_M1.log", "b3_strip_check_planted_1.3.log", "b3_strip_check_planted_2.2.log",
   ("drv.log", "b3_checks_all.log", {"subset": True})])
U("b3_strip_M3", "b3", "$PY b3_checks_all.py --only=b3_strip_check_M3 > drv.log 2>&1; exit 0",
  ["b3_strip_check_M3.log", ("drv.log", "b3_checks_all_M3.log", {"subset": True})])
U("b3_taylor", "b3", "$PY b3_checks_all.py --only=b3_taylor_rational,b3_taylor_rational_mut_eq > drv.log 2>&1; exit 0",
  ["b3_taylor_rational.log", "b3_taylor_rational_mut_eq.log", ("drv.log", "b3_checks_all_taylor_mut.log", {"rsubset": True})])
U("b3_outer_m1_lc", "b3", "$PY b3_outer_m1.py 120 --gauge=lc --prec=640 --xs=0.5,0.7071067811865475244,0.8,0.95,1 "
  "--out=b3_outer_m1_lc_K120.json > b3_outer_m1_lc_K120.log 2>&1", ["b3_outer_m1_lc_K120.json", "b3_outer_m1_lc_K120.log"])
U("b3_outer_m1_centre", "b3", "$PY b3_outer_m1.py 120 --gauge=centre --prec=640 --xs=0.5,0.7071067811865475244,0.8,0.95,1 "
  "--out=b3_outer_m1_centre_K120.json > b3_outer_m1_centre_K120.log 2>&1",
  ["b3_outer_m1_centre_K120.json", "b3_outer_m1_centre_K120.log"])
U("b3_outer_M5", "b3", "$PY b3_outer_M.py 5 70 --prec=400 --out=b3_outer_M5_K70.json > b3_outer_M5_K70.log 2>&1",
  ["b3_outer_M5_K70.json", "b3_outer_M5_K70.log"])
U("b3_scan_all", "b3", "$PY b3_scan_all.py > b3_scan_all.log 2>&1", ["b3_scan_all.log"])
U("b3_scan_M5", "b3", "$PY b3_scan_all.py --set=M5 > b3_scan_M5.log 2>&1", ["b3_scan_M5.log"])
U("b3_pole_x08", "b3", "$PY b3_pole_stability.py b3_outer_M3_K100.json B0 --x=0.8 --target=1.653,-0.696 --r=0.5 --Ks=100,94,88,80 "
  "> b3_pole_stability_M3_B0.log 2>&1", ["b3_pole_stability_M3_B0.log"])
U("b3_pole_x1", "b3", "$PY b3_pole_stability.py b3_outer_M3_K100.json B0 --x=1 --target=0.711,0.0 --r=0.3 --Ks=100,97,94,90,86,80 "
  "> b3_pole_stability_M3_B0_x1.log 2>&1", ["b3_pole_stability_M3_B0_x1.log"])
U("b3_double_noise", "b3", "$PY b3_double_noise.py > b3_double_noise.log 2>&1", ["b3_double_noise.log"])
U("b3_majorant", "b3", "$PY b3_majorant_recursion.py > b3_majorant_recursion.log 2>&1", ["b3_majorant_recursion.log"])

# b5 -------------------------------------------------------------------------------------------------------------
for n, c in [("b5_system", "b5_system.py"), ("b5_formulas", "b5_formulas.py"),
             ("b5_numeric_residual", "b5_numeric.py residual"),
             ("b5_numeric_lip", "b5_numeric.py lip --Z=0.0085 --kappa=0.3"),
             ("b5_bounds_check", "b5_bounds.py check"), ("b5_data", "b5_data.py"),
             ("b5_path_n1e8", "b5_path.py --n=1e8"), ("b5_label_check", "b5_label.py check")]:
    U(n, "b5", wrapped(c, n + ".log") + "; exit 0", [n + ".log"])
U("b5_bounds_k03", "b5", "$PY b5_bounds.py --kappa=0.3 --Z=0.0085 --json=b5_bounds_k0.3_Z0.0085.json > b5_bounds_k0.3_Z0.0085.log 2>&1; exit 0",
  ["b5_bounds_k0.3_Z0.0085.json", "b5_bounds_k0.3_Z0.0085.log"])
U("b5_bounds_rp", "b5", wrapped("b5_bounds.py --kappa=0.3 --Z=0.0085 --rp=0.15", "b5_bounds_rp.log") + "; exit 0", ["b5_bounds_rp.log"])
U("b5_bounds_scan", "b5", "(" + "; ".join(f"$PY b5_bounds.py {a}; echo \"exit $?\"" for a in [
    "--kappa=0.25 --Z=0.0075,0.0082,0.0097", "--kappa=0.35 --Z=0.0075,0.0082,0.0097", "--kappa=0.3 --Z=0.0085,0.009,0.0091"])
  + ") > b5_bounds_scan.log 2>&1; exit 0", ["b5_bounds_scan.log"])
U("b5_label", "b5", "$PY b5_label.py --json=b5_label.json > b5_label.log 2>&1; exit 0", ["b5_label.json", "b5_label.log"])
U("b5_label_mutations", "b5", "(" + "; ".join(f"$PY b5_label.py check --mutate={m}; echo \"exit $?\"" for m in ["Ct2", "scale"])
  + ") > b5_label_mutations.log 2>&1; exit 0", [("b5_label_mutations.log", None, {"rsubset": True})])
MUT = [("b5_path.py --n=1e8 --mutate=stokes", None), ("b5_system.py --mutate=epsCB", None), ("b5_system.py --mutate=theta", None),
       ("b5_system.py --mutate=t5", None), ("b5_formulas.py --mutate=res", None), ("b5_numeric.py residual --mutate=offsol", None),
       ("b5_bounds.py check --mutate=res", None), ("b5_bounds.py check --mutate=jacP", None),
       ("b5_bounds.py --kappa=0.3 --Z=0.0085 --mutate=jac", None), ("b5_bounds.py --kappa=0.3 --Z=0.0085 --mutate=series", None),
       ("b5_data.py --mutate=gauge", None), ("b5_threshold.py --mutate=sum", None)]
U("b5_mutations", "b5", "(" + "; ".join(f"echo '== python3 {c}'; $PY {c}; echo \"   exit $?\"" for c, _ in MUT)
  + ") > b5_mutations.log 2>&1; exit 0", ["b5_mutations.log"])

# b7 -------------------------------------------------------------------------------------------------------------
U("b7_box", "b7", "$PY b7_adjoint.py box --hr=1.1e-8 --hi=1e-8 --out=b7_box.json > b7_box.log 2>&1; exit 0", ["b7_box.json", "b7_box.log"])
U("b7_adjoint", "b7", "$PY b7_adjoint.py adjoint --box=b7_box.json --out=b7_adjoint.json > b7_adjoint.log 2>&1; exit 0",
  ["b7_adjoint.json", "b7_adjoint.log"])
U("b7_point", "b7", "$PY b7_adjoint.py point --out=b7_box_point.json > b7_point.log 2>&1; exit 0", ["b7_point.log", ("b7_box_point.json", None)])
U("b7_check", "b7", "$PY b7_adjoint.py check --adj=b7_adjoint_point.json --start=b7_box_point.json > b7_checks.log 2>&1; exit 0", ["b7_checks.log"])
U("b7_mutT", "b7", "$PY b7_adjoint.py adjoint --box=b7_box_point.json --out=b7_adjoint_point_mutT.json --mutate=transpose > b7_adjoint_point_mutT.log 2>&1; exit 0",
  ["b7_adjoint_point_mutT.json", ("b7_adjoint_point_mutT.log", "b7_adjoint_mutT.log")])

# single scripts -------------------------------------------------------------------------------------------------
U("lemma6_sector", "misc", "$PY lemma6_sector.py --json=lemma6_sector_1e-9.json > /dev/null 2>&1; exit 0", ["lemma6_sector_1e-9.json"])
U("family_amps", "misc", "$PY family_amps.py > family_amps.log 2>&1; exit 0", ["family_amps.log", "family_amps_K11_J500.json"])
U("krawczyk_vi", "misc", "$PY validated_int.py krawczyk 1e-9 > krawczyk_vi.log 2>&1; exit 0", ["validated_int_krawczyk_1e-9.json"])
U("homega_real", "misc", "$PY homega_interp.py real > homega_real.log 2>&1; exit 0", ["logs/homega_interp.json"])
U("homega_mutate", "misc", "$PY homega_interp.py real --mutate > homega_mutate.log 2>&1; exit 0", ["logs/homega_interp_mutate.json"])
U("lemma6b1_check", "misc", "$PY lemma6b1_cover.py check --json=lemma6b1_check_1e-9.json > lemma6b1_check.log 2>&1; exit 0", ["lemma6b1_check_1e-9.json"])
FIRST = ["b3_outer_M5", "b3_outer_m1_lc", "b3_outer_m1_centre", "b7_box", "b7_point", "krawczyk_vi", "b3_scan_all", "b3_scan_M5", "b3_strip_M3", "b3_strip_M1", "b7_adjoint"]
