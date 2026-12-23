import sys, json
sys.path.insert(0, "/home/nathan/Source/choptuik-1076s/solver/inner_stokes")
import sheetcount as S
WF = 0.20654321
PTS = [(3.6998456, complex(-0.007500903393507712, -0.5361179124124754)), (3.7060956, complex(-0.010611965770381341, -0.5352187105369965)),
       (3.7076581, complex(-0.012302092150544583, -0.5361256248707736)), (3.6873456, complex(-0.0030039202158461927, -0.5399412357516248)),
       (3.7394940, complex(-0.007676229818889036, -0.5144386829667588)), (3.7404706, complex(-0.005561994903575563, -0.513863378959102)),
       (3.7467206, complex(0.0006533409453522769, -0.5141515809672403)), (3.7592206, complex(0.01303707602175005, -0.5263031509601389)),
       (3.7685956, complex(0.030191884210382984, -0.5847958490550353)), (3.7873456, complex(0.022307408573540587, -0.5984653258584408))]


def one(p):
    A, F3 = p
    st = S.jac_stats(A, WF, F3)
    return dict(A=A, F3re=F3.real, F3im=F3.imag, **st)


def main():
    import multiprocessing as mp
    with mp.get_context("spawn").Pool(8) as pool:
        res = pool.map(one, PTS)
    json.dump(res, open("/home/nathan/Source/out-1076s/diagR/jac_gap.json", "w"))
    for r in sorted(res, key=lambda r: r["A"]):
        print(f"A {r['A']:.7f} det {r['det']:.4g} smin {r['smin']:.4g} smax {r['smax']:.4g} ratio {r['smin']/r['smax']:.4f} ymax {r['ymax_path']:.3g} r3 {r['r3']:.2g}", flush=True)


if __name__ == "__main__":
    main()
