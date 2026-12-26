import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-1326s5low/solver/inner_conv")
import series_low as S
D, M, J, st = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
for a in [float(x) for x in sys.argv[5:]]:
    g = S.load(st, M, J, a)
    dst, rec = S.solve("/home/nathan/Source/out-1326s5low/check2", 5, D, M, J, a, g)
    print(json.dumps(dict(D=D, M=M, J=J, a=a, Delta=rec.get("Delta"), seconds=rec["seconds"], exit=rec["exit"])), flush=True)
