# Fifth batch: detla's recorded vectors (the file the inventory leaves out as test data) and the selftest that compares
# them; the drivers of the b3 and b5 logs whose shared summary logs are compared in classify.py.
UNITS = []


def U(id, fam, cmd, outs, exp=0, limit=None):
    UNITS.append({"id": id, "fam": fam, "cmd": cmd, "outs": outs, "exp": exp, "limit": limit or 1800})


U("e_detla_selftest", "misc", "$PY detla.py --selftest > detla_selftest.log 2>&1", [], exp=0)
U("e_detla_record", "misc", "$PY detla.py --record > detla_record.log 2>&1; exit 0", ["data/detla_vectors.json"])
U("e_probe_rows10_11_1e-3", "lemmas_M",
  "$PY lemma6b1_cover_M.py probe --M=3 --rad=1e-3 --rows=10,11 > lemmas_M_runs/probe_M3_row11_1e-3.log 2>&1; exit 0",
  ["lemmas_M_runs/probe_M3_row11_1e-3.log"])
