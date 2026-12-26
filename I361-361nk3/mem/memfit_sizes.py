"""rows of memfit.sizes, importable without running the fit"""
def sizes(blk):
    J, MB, NB = blk; Y = (J + 1) * len([m for m in range(-MB, MB + 1) if m % 2]); C = (J + 1) * len([m for m in range(-NB, NB + 1) if m % 2 == 0])
    top = MB + 131; e = len([m for m in range(0, top + 1) if m % 2])          # 131: harmonics of the center's c
    return Y + C + 1, Y * (2 * (J + 1) * e)                                  # n, rows of Y times columns of the e set
