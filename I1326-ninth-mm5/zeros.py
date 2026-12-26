# Delta and the sign changes per half period of the center values of each state named
import glob, os, sys
import numpy as np
import ladder_n as L
t = np.linspace(0, np.pi, 4001)[:-1]
for pat in sys.argv[1:]:
    for p in sorted(glob.glob(pat))[-1:]:
        M, J, a, w, Y, Z = L.read(p)
        out = []
        for F in (Y, Z):
            for j in (0, 1):
                c = np.array([complex(v) for v in F[j]]); h = np.arange(len(c))
                f = np.real(np.exp(1j * np.outer(t, 2 * h + 1)) @ c)
                s = np.sign(np.append(f, -f[0])); out.append(int((s[1:] != s[:-1]).sum()))
        print(f"{p.split('/newton/')[-1] if '/newton/' in p else p.split('/')[-1]}: Delta {2 * np.pi / w:.7f}  zeros Y0 Y1 Z0 Z1 {out}")
