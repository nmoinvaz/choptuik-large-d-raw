import sys, time, json
sys.path.insert(0, "/home/nathan/Source/choptuik-89hb/solver/inner_conv")
import far_weighted_whole as W
S = "/home/nathan/Source/out-89hb/raw0/I89-low-dh370/states/u_13_90_100.npz"
for J0 in (90.0,):
    o = W.run(S, 90, 13, 27, 41, 102, 2.0, J0, d2=0.72, label="control M13")
    print(json.dumps({k: v for k, v in o.items() if k != "lam_test_dN"}, default=str)[:3000])
