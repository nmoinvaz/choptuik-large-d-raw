import sys, mpmath as mp
sys.path.insert(0, sys.argv[1]); from ladder_accel import epsilon
mp.mp.dps = 40
S = [2 + mp.mpf('0.3') * mp.mpf('-0.4')**n + mp.mpf('0.1') * mp.mpf('0.2')**n for n in range(5)]
print("two geometric terms, limit 2: order 4", mp.nstr(epsilon(S, 2), 20), "order 2", mp.nstr(epsilon(S, 1), 12))
S = [2 + mp.mpf('0.3') / (n + 4)**3 for n in range(5)]
print("algebraic n^-3, limit 2:      order 4", mp.nstr(epsilon(S, 2), 12), "order 2", mp.nstr(epsilon(S, 1), 12), "last", mp.nstr(S[-1], 12))
