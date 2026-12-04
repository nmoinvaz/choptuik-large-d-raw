"""Which M of plan_probe.py's B list start from a state at another M (so go through driver.resample_z, numpy FFT).
    cd <hp dir> && python which_resampled.py"""
import sys
sys.path.insert(0, ".")
import highm_check as H
for M in (8, 16, 32, 48, 64, 80, 96, 128):
    p = H.source_for(M)
    zh, zl, m = H.load(p)
    print(M, p.split("/")[-1], "state M", m["M"], "resampled" if M != m["M"] else "own M, no resample")
