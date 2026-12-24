import sys, os, json, importlib.util, numpy as np
name = sys.argv[1]; d = os.path.expanduser(f'~/out360cutsecrev/faults/{name}')
sys.path.insert(0, d)
spec = importlib.util.spec_from_file_location('nkf', os.path.join(d, 'nk_cut_second.py')); N = importlib.util.module_from_spec(spec); spec.loader.exec_module(N)
cen = N.load(os.path.join(d, 'centre_M9.json'))
b = N.Bounds(cen, 4.0, 16.0, 110); o = b.bounds_Z(); Y0 = b.y0()
rr = b.radii(o['Z'], Y0)
out = dict(name=name, block=o['block'], win_Y=o['win_Y'], win_c=o['win_c'], farj_Y=o['farj_Y'], farj_c=o['farj_c'], Z=o['Z'], Y0=Y0, Aop=b.Aop(), K=b.K(3.5e-10), tailw=o['tailw'], tot_om=float(o['tot'][-1]),
           rmin=rr[0] if rr else None, rmax=rr[1] if rr else None, r_orig=b.original(rr[1]) if rr else None)
print(json.dumps(out))
