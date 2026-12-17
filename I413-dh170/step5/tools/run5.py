# runs the archive's own step5_run.py; only repo_root() is given the checkout, which holds ecf4904e (the work copy is already extracted)
import os, sys
ARCH = os.path.expanduser("~/Source/i413-x86/solver/proof")
sys.path.insert(0, ARCH)
import step5_run
step5_run.repo_root = lambda: os.path.expanduser("~/Source/choptuik-large-d")
sys.exit(step5_run.main())
