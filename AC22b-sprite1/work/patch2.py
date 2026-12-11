s=open('sing.py').read()
old=s[s.index("    ok, _ = run_planted(circles, sigma, K, scale, mutate=mut, tol_s=float(opt('tol', '0.01')))"):]
new='''    Lmax, depth = int(opt('Lmax', '4')), int(opt('depth', '2'))
    ok, res = run_planted(circles, sigma, K, scale, mutate=mut, tol_s=float(opt('tol', '0.01')), Lmax=Lmax, depth=depth)
    npass = sum(1 for _, o, _ in res if o)
    if mut:
        # every mutated case must fail
        print('mutated plant (%s): %d of %d cases passed' % (mut, npass, len(res)), '-> control', 'fires' if npass == 0 else 'DOES NOT FIRE')
        sys.exit(0 if npass == 0 else 1)
    print('planted test: %d of %d cases pass' % (npass, len(res)), 'passes' if ok else 'FAILS')
    sys.exit(0 if ok else 1)
'''
s=s.replace(old,new)
open('sing.py','w').write(s)
