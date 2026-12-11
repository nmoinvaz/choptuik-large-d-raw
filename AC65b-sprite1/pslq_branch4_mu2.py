# exploratory (not in the repository): PSLQ of mu_2 (delta-form, branch lam0 = -5) against small bases of exp/erf/Ei constants at 200 digits
import json, mpmath as mp
mp.mp.dps = 200
rec = json.load(open('SPRITE_OUT/hier_B_b4_delta.json'))
mu = [mp.mpf(x) for x in rec['lam']]
x = mu[2]
print('mu2 =', mp.nstr(x, 40))
E = mp.e**mp.mpf(0.5); s2 = mp.sqrt(2); sp = mp.sqrt(mp.pi)
cands = {'e^{1/2}': E, 'e^{-1/2}': 1/E, 'e': mp.e, 'e^-1': 1/mp.e, 'sqrt(pi)': sp, 'pi': mp.pi, 'erf(1/sqrt2)': mp.erf(1/s2), 'erfc(1/sqrt2)': mp.erfc(1/s2),
         'sqrt(pi e)erfc(1/sqrt2)': sp*E*mp.erfc(1/s2), 'Ei(1/2)': mp.ei(mp.mpf(1)/2), 'Ei(-1/2)': mp.ei(-mp.mpf(1)/2),
         'e^{1/2}Ei(-1/2)': E*mp.ei(-mp.mpf(1)/2), 'e^{-1/2}Ei(1/2)': mp.ei(mp.mpf(1)/2)/E, 'ln2': mp.log(2), 'ln3': mp.log(3)}
bases = [['e^{1/2}','e^{-1/2}'], ['e^{1/2}','e^{-1/2}','e','e^-1'], ['erf(1/sqrt2)','erfc(1/sqrt2)','sqrt(pi)'],
         ['sqrt(pi e)erfc(1/sqrt2)','e^{1/2}','e^{-1/2}'], ['e^{1/2}Ei(-1/2)','e^{-1/2}Ei(1/2)','e^{1/2}','e^{-1/2}'],
         ['Ei(1/2)','Ei(-1/2)','e^{1/2}','e^{-1/2}'], ['ln2','ln3','pi'], ['sqrt(pi)','pi','e^{1/2}']]
for b in bases:
    r = mp.pslq([x, mp.mpf(1)] + [cands[n] for n in b], maxcoeff=10**6, maxsteps=200000)
    print([ 'mu2', '1'] + b, '->', r)
print('control mu1 vs [1]:', mp.pslq([mu[1], mp.mpf(1)], maxcoeff=10**6, maxsteps=100000))
