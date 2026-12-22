"""late family of the tuned harmonics 3 and 5, from the serial expansion and gamma-function Kummer terms (own code)"""
import sys, time
sys.path.insert(0, "../../choptuik-large-d/solver/inner_amp")
import mpmath as mp, amp_flint as AF
mp.mp.dps = 50
J = int(sys.argv[1])
t = time.time(); A = AF.Amp(1.0, 5, J); A.run(verbose=False)
w = AF.to_mp(A.w).real if not isinstance(A.w, float) else mp.mpf(A.w)
def T(k, l):
    a, b = (1 + 1j * k * w) / 2, (2 + 1j * k * w) / 2
    return mp.exp(mp.loggamma(a + l) - mp.loggamma(a) + mp.loggamma(b + l) - mp.loggamma(b) - mp.loggamma(l + 1))
print("w", mp.nstr(w, 12), "2pi/w", mp.nstr(2 * mp.pi / w, 10), f"{time.time() - t:.0f} s")
for mu in (1, 3, 5):
    X = [AF.to_mp(r[A.H + mu]) for r in A.d[mu]]
    for k in (-1, 1, 3, 5):
        q = [X[l] / T(k, l) for l in (J // 4, J // 2, J)]
        print(f"mu {mu} family {k:2d}: change J/4 to J/2 {mp.nstr(abs(q[1]-q[0])/abs(q[1]),3)}, J/2 to J {mp.nstr(abs(q[2]-q[1])/abs(q[2]),3)}, |q(J)|/|X0| {mp.nstr(abs(q[2])/abs(X[0]),4)}")
