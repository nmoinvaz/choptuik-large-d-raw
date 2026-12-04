# one control unit for the cross-platform comparison with F3 (dh370's step5-F3 logs, Fedora): the certified M = 3 cover ray of w_cover_M3_cert
# with DETLA_LA_PERTURB_QR=N (N = 1 changed nothing; N = 50 is the rerun; la.py: flips the last bit of Q[0, 0] of the first `qr` call). Its log must differ from the unperturbed one,
# or the identity with F3 would not show anything.
from units_w import U, UNITS, C3, P3  # noqa: F401
UNITS[:] = []
U("w_perturb_cover_M3_cert_ray", "lemma6b1_M",
  f"export DETLA_LA_PERTURB_QR=50; $PY lemma6b1_cover_M.py ray --c1 {C3} > lemmas_M_runs/cover_M3_cert_ray.log 2>&1; echo \"ray $?\" >> rcs.txt; exit 0",
  ["lemmas_M_runs/cover_M3_cert_ray.log"], 3 * 3600, keep=["lemma6b1_runs_M3_cert/ray.json"])
FIRST = [u["id"] for u in UNITS]
