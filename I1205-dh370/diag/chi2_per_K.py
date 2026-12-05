import sys, math
sys.path.insert(0,'/home/nathan/Source/choptuik-1205/hp')
import delta_end as de
for name in ("A","B"):
    sd=de.SetData(name); y=sd.y_real()
    for li,(lv,i0) in enumerate(zip(sd.levels,sd.starts)):
        f=lv.fits(y[i0:])
        print(f"set {name} level {li} D_min {de.LEVELS[name][li]} rows {lv.n} kmax {lv.kmax}")
        row=[]
        for K in range(de.KMIN,lv.kmax+1):
            e=f[K]
            row.append(f"K{K}:{e['chi2']/e['dof']:.3g}/{(e['maxr'] if e['maxr'] is not None else float('nan')):.3g}{'*' if e['ok'] else ''}")
        print("  "+" ".join(row))
