"""box_ballmid.py <certify_M2.py box arguments>: certify_M2.py with C2.MUTATE = {ballmid} (the old ball-midpoint centre and q); the
real-leg control of the fix (the ckpt's key must carry mutate ["ballmid"], see ballmid_ckpt.py)."""
import sys
sys.path.insert(0, "/home/nathan/Source/choptuik-360s5/solver/proof")
import certify_M2 as M2, certify_M2_lohner as C2
C2.MUTATE.add("ballmid")
sys.argv = ["certify_M2.py"] + sys.argv[1:]
sys.exit(M2.main())
