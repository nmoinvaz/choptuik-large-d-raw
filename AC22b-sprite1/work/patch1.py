s=open('sing.py').read()
old_start=s.index("def da_solve(c, L, M, N):")
old_end=s.index("def polyval(p, u):")
new='''def da_solve(c, L, M, N):
    """P, Q, R coefficient lists (P(0) = 1) from c_0..c_{L+M+N+2}; the linear solve in python-flint at 320 bits."""
    from flint import arb, arb_mat, ctx
    ctx.prec = 320
    nunk = L + M + N + 2
    ca = [arb(mp.nstr(t, 80, strip_zeros=False)) for t in c[:nunk + 1]]
    A = arb_mat(nunk, nunk)
    b = arb_mat(nunk, 1)
    for k in range(nunk):
        for i in range(1, L + 1):
            if i <= k:
                A[k, i - 1] = (k - i + 1)*ca[k - i + 1]
        for i in range(M + 1):
            if i <= k:
                A[k, L + i] = ca[k - i]
        if k <= N:
            A[k, L + M + 1 + k] = arb(-1)
        b[k, 0] = -(k + 1)*ca[k + 1]
    x = A.solve(b)
    f = lambda i: mp.mpf(x[i, 0].mid().str(70, radius=False))
    P = [mp.mpf(1)] + [f(i) for i in range(L)]
    Q = [f(L + i) for i in range(M + 1)]
    R = [f(L + M + 1 + i) for i in range(N + 1)]
    return P, Q, R


'''
s=s[:old_start]+new+s[old_end:]
s=s.replace("return mp.polyroots(p[::-1], maxsteps=300, extraprec=300)","return mp.polyroots(p[::-1], maxsteps=200, extraprec=60)")
s=s.replace("""                except ZeroDivisionError:
                    continue""","""                except (ZeroDivisionError, ValueError, FloatingPointError):
                    continue""")
open('sing.py','w').write(s)
