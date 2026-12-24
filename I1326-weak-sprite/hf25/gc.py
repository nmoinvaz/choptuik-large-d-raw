"""gap_count.py with areas 3 and 4 cut at w 2.55 and 2.50 (in the rows above the solver's arc runs into a singularity)"""
import sys
sys.path.insert(0, "/home/sprite/whf/solver/inner_stokes")
import gap_count as G
G.GAPS = {"3": ((0.25, 0.1, 15), (1.05, 0.1, 16)), "4": ((1.65, 0.1, 24), (1.80, 0.1, 8))}
sys.exit(G.main())
