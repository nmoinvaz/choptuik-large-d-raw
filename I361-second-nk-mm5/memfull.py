"""memfull.py W CENTRE J,M,N n: nk_second.py's double-double block alone with the chunk sizes cut in the ratio n / 16465, so
that every work array scales as n^2 as it does at n = 16465; prints the peak of the process"""
import sys
sys.path.insert(0, sys.argv[1])
import nk_second as ns

n = int(sys.argv[4])
ns.DD_BLOCK, ns.ROWS = round(ns.DD_BLOCK * n / 16465), round(ns.ROWS * n / 16465)
print(f"DD_BLOCK {ns.DD_BLOCK}, ROWS {ns.ROWS}")
sys.argv = ["nk_second.py", "block", "--centre", sys.argv[2], f"--blk={sys.argv[3]}"]
raise SystemExit(ns.main())
