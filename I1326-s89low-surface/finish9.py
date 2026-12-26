"""Solution 9 at D 19: the two solves its row still needs, J 1600 at a 0.0499 (mode J) and at a 0.0479 (mode a), both from the J 1380 state."""
import json, sys

sys.path.insert(0, r"C:\Users\nathan\Source\choptuik-1326s89\solver\inner_conv")
import series_low_a as S

O = "C:/Users/nathan/Source/out-1326s89"
mode = sys.argv[1]
a = 0.0499 if mode == "J" else 0.0479
W = S.Walk(f"{O}/walk9", 9, f"{O}/bin/ladder_newton_m.exe", 2 if mode == "J" else 1)
path, rec = W.solve("19", 81, 1600, a, S.load(f"{O}/walk9/states/s9_D19_M81_J1380_a0.0499.txt", 81, 1600, a))
with open(f"{O}/walk9/fin9_{mode}.json", "w") as f:
    json.dump(rec, f)
