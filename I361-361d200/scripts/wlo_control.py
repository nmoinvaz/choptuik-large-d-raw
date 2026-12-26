"""wlo_control.py: Wide.second must refuse a frequency bound that does not clear Lemma 9's Cauchy radius."""
import sys, types
sys.path.insert(0, "C:/Users/nathan/Source/choptuik-361d200/solver/inner_conv")
import nk_box_second_wide as w
w.Wide.second(types.SimpleNamespace(wlo=1.9))
raise SystemExit("not refused")
