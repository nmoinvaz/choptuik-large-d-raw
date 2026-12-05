import sys, numpy as np
sys.path.insert(0, '/home/sprite/out1196/scripts')
import disc as Dc, states as St
S = St.load('D3.045'); nd = St.march_to(S, 0.014457544581376956, base=0.01); M = S['M']
Fc, fr = Dc.harmonics(nd['c'][None, :], even=True); Fc = Fc[0]
pos = np.where(fr >= 0)[0]; h = fr[pos]; amp = np.abs(Fc[pos]) * 2
order = np.argsort(h); h, amp = h[order], amp[order]
print('even harmonics of c at the valley: h, log10 amplitude')
print([(int(hh), round(float(np.log10(a + 1e-30)), 1)) for hh, a in zip(h, amp) if hh % 40 == 0 or hh in (2, 10, 20, 30)])
print('c at theta* =', nd['c'].min(), 'max', nd['c'].max(), 'x', nd['x'])
# truncation of harmonics where amplitude < 1e-14 of the largest
for floor in (1e-10, 1e-12, 1e-14):
    ok = amp > floor * amp.max(); print('floor', floor, 'highest harmonic above floor', int(h[ok].max()))
