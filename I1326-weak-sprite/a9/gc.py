"""gap_count.py with one more area, 9: A 2.45 to 3.95, w 0.30 to 1.10 (solution 1 at A 2.7265, w 1.0156 lies in it)"""
import os, sys
sys.path.insert(0, os.path.expanduser("~/wa9/solver/inner_stokes"))
import gap_count as G
G.GAPS = {"9": ((2.45, 0.1, 16), (0.30, 0.1, 9))}
sys.exit(G.main())
