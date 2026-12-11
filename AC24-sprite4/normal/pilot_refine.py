import sys, json, time
sys.path.insert(0, '/home/sprite/wac24/solver/harmony/stokes')
import embedded_eps_n as E
d = json.load(open("scan_normal.json"))["brackets"]
k = int(sys.argv[1])
b = d[str(k)][-1]
print("k", k, "bracket", b, flush=True)
t = time.time()
r = E.refine_normal((k, b, ""))
print(json.dumps({x: r[x] for x in r if x in ("k", "digits_agree")}), r["A"]["eps"][:50], r["B"]["eps"][:50], r["A"]["seconds"], r["B"]["seconds"], "total", round(time.time()-t, 1), "s")
print("centre", r["B"]["t_centre"], r["B"]["v_centre"], r["B"]["w_centre"], "G", r["A"]["G"], r["B"]["G"])
