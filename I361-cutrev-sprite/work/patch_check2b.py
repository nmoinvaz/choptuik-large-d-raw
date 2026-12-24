p='/home/sprite/w361cutrev/solver/inner_conv/trunc_cut_check2.py'; t=open(p).read()
old="    return 1 if FAILS else 0\n\n\ndef main():"
new='''    # B7: x = rho |E| / 2 above 38 is refused with a message (the tail's factorial overflows a float there), x = 37 runs
    big = lambda x: K.Fld.of([[Z0, Z0, acb(2 * x / rho), Z0, Z0]], L)
    try: K.cut_exponential(big(45.0), rA, 40, L); got = "no refusal"
    except AssertionError as err: got = str(err)
    except OverflowError as err: got = "OverflowError: " + str(err)
    check(f"B7 x = 45 is refused: {got[:90]}", "38" in got and "Overflow" not in got)
    c37 = K.cut_exponential(big(37.0), rA, 40, L); check(f"B7 x = 37 runs: c has {c37.N + 1} powers, remainder {c37.e:.2e}", np.isfinite(c37.e))
    return 1 if FAILS else 0


def main():'''
assert old in t; t=t.replace(old,new,1); open(p,'w').write(t)
