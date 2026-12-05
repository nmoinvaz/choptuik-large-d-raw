import sys, json
for l in sys.stdin:
    r=json.loads(l); print(r["seg"], r["x"], "Np",r["Np"],"mut",r["mutate"] or "-","A",r["A"],"k",r["kappa"],"| node_rel", " ".join(f"{v:.1e}" for v in r["node_rel"]), "| trans", f"{r[chr(116)+chr(114)+chr(97)+chr(110)+chr(115)+chr(95)+chr(114)+chr(101)+chr(108)]:.1e}", "| steps", r["steps"], "wall", r["wall"])

