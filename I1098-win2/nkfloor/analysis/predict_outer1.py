import datetime as dt
utc = lambda s: dt.datetime.strptime(s, "%Y-%m-%d %H:%M:%S")
T0 = utc("2026-12-02 08:31:10")           # outer 0 start
E0 = utc("2026-12-04 15:20:34")           # outer 0 end = outer 1 start
# measured, outer 0 (nk.jsonl, rls.log)
tot0 = 197364.3; jac = 45179.2; tgt_solve = 2901.81; tgt_line = 49585
R0 = tgt_line - jac - tgt_solve           # the first residual
it0, it1, it2 = 7425.0, 27364.5, 110212.0
rest = tot0 - tgt_line - it0 - it1 - it2  # two residuals (inner start, target after)
fw_solve, trials1, c_solve, trials2 = 29048.88, (dt.datetime(2026,12,3,19,18,57)-dt.datetime(2026,12,3,16,25,50)).total_seconds(), 61005.98, (dt.datetime(2026,12,4,14,58,33)-dt.datetime(2026,12,4,12,15,43)).total_seconds()
print(f"R first {R0:.0f} s, rest {rest:.0f} s; it 2 = {fw_solve:.0f} fwd solve + {trials1:.0f} trials + {c_solve:.0f} central solve + {trials2:.0f} trials = {fw_solve+trials1+c_solve+trials2:.0f} (logged {it2})")
retry = c_solve + trials2
print(f"the retry (central solve + its 7 trials) {retry:.0f} s = {100*retry/it2:.0f}% of it 2, {100*retry/tot0:.0f}% of outer 0")
print(f"outer 0 stopped at the floor after the forward step's trials: {tot0-retry:.0f} s ({(tot0-retry)/3600:.1f} h), without it 2: {tot0-it2:.0f} s ({(tot0-it2)/3600:.1f} h)")
print("products: forward s/product", {k: round(v, 1) for k, v in dict(target=2901.78/2, it0=5885.5/4, it1=25987.6/18, it2=29048.36/21).items()}, "central it 2", round(61005.6/21, 1))
# outer 1 as the running process will do it (central on, PC refresh at the target; earlier tails' counts)
Rc = 61005.6/21; Rf = 1437.0
tr = 1450.0
n2 = (21+21+22)/3; n3 = (21+23+23)/3
parts = [("F(z) first", R0), ("target GCR 25 products, central", 25*Rc), ("PC refresh (Jacobian, as outer 0's)", jac+0.5), ("target solve, 2 products", 2*Rc),
         ("inner start residual", tr), ("it 0: 4 products + trial", 4*Rc+tr), ("it 1: 18 products + trial", 18*Rc+tr), (f"it 2: {n2:.1f} products + trial", n2*Rc+tr),
         (f"it 3: {n3:.1f} products + trial", n3*Rc+tr), ("target F after", tr)]
tot = 0
t = E0
for name, s in parts:
    tot += s; t = E0 + dt.timedelta(seconds=tot)
    print(f"  {name:42s} {s:9.0f} s  cum {tot:9.0f} s  {t:%d %b %H:%M}")
print(f"outer 1 as running: {tot:.0f} s ({tot/3600:.1f} h), ends {E0+dt.timedelta(seconds=tot):%Y-%m-%d %H:%M} UTC; ratio to outer 0 {tot/tot0:.2f} (earlier tails: 1.64, 1.54, 1.65)")
for r in (1.54, 1.64, 1.65):
    print(f"   by ratio {r}: {E0+dt.timedelta(seconds=r*tot0):%Y-%m-%d %H:%M}")
print("printed prediction (outer 0's 197364 s):", E0 + dt.timedelta(seconds=197364))
saved = retry
E0f = E0 - dt.timedelta(seconds=saved)
print(f"with the fix from the start: outer 0 ends {E0f:%Y-%m-%d %H:%M} (earlier by {saved/3600:.1f} h); outer 1 (same cost) ends {E0f+dt.timedelta(seconds=tot):%Y-%m-%d %H:%M}")
cap = T0.replace(second=9) + dt.timedelta(seconds=1440000)
print("cap 1440000 s from the tail start 2026-12-02 08:31:09:", cap)
print("outer 2 (0.84-0.91 of outer 0):", [f"{E0+dt.timedelta(seconds=tot+x*tot0):%d %b %H:%M}" for x in (0.84, 0.87, 0.91)])
