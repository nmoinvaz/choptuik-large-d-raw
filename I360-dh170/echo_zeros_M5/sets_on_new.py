"""sets_on_new.py BOX RAWCLONE [--selftest]: theorem_A_sets_M5_s2.py's M = 5 check (its inputs, its mutations) with BOX as the box file."""
import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import theorem_A_sets_M5_s2 as S
box, raw = sys.argv[1], sys.argv[2]
S.setup()
S.T.CERT[5] = box
res = []
cases = [(None, True), ("decimal", True), ("wide", False), ("centre", False), ("kbox", False), ("six_a", False)] if "--selftest" in sys.argv else [(None, True)]
for mut, want in cases:
    S.T.XC[5] = (S.OUTER[mut],) + S.XC_S2[1:] if mut == "wide" else S.XC_S2
    ok = S.T.verdict(5, raw, "decimal" if mut == "wide" else mut, quiet=True)
    res.append(ok == want)
    print(f"  mutation {mut}: holds {ok} (must be {want}): {'ok' if ok == want else 'WRONG'}", flush=True)
print(f"SETS ON {box.split('/')[-1]}: {'PASS' if all(res) else 'FAIL'}")
sys.exit(0 if all(res) else 1)
