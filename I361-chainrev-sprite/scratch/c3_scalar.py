import numpy as np
rng = np.random.default_rng(3)
def solve(E, rho, n):
    c = np.zeros(n); c[0] = 1.0
    for j in range(1, n): c[j] = rho / 2 / j * sum(c[k] * E[j - 1 - k] for k in range(j) if j - 1 - k < len(E))
    return c
worst = [0, 0]
for trial in range(200):
    N = 40; rho = 1 / 36; E = rng.standard_normal(N + 1) * rng.random() ** 3 * 4.0 * np.exp(-rng.random() * np.arange(N + 1) / 8); E *= 112.6 / np.abs(E).sum() * rng.random()
    Ee = 10 ** rng.uniform(-6, -1); R = np.zeros(N + 40); R[:N + 40] = rng.standard_normal(N + 40) * np.exp(-rng.random() * 2 * np.arange(N + 40) / 10); R *= Ee / np.abs(R).sum()
    Ef = np.zeros(N + 40); Ef[:N + 1] = E; n = 400
    ct = solve(Ef + R, rho, n); cm = solve(Ef, rho, n)
    x = rho * (np.abs(E).sum() + Ee) / 2; d = np.abs(ct - cm).sum(); b = rho / 2 * np.exp(2 * x) * Ee; worst[0] = max(worst[0], d / b)
    for lam in (1.02, 1.1, 1.3, 1.8):
        wn = (np.abs(E) * lam ** np.arange(N + 1)).sum(); k = np.arange(n); lhs = np.abs(cm[N + 1:]).sum(); rhs = lam ** (-(N + 1)) * np.exp(rho * lam * wn / 2)
        worst[1] = max(worst[1], lhs / rhs)
print("max |dc| / bound", worst[0], " max tail / weighted bound", worst[1])
