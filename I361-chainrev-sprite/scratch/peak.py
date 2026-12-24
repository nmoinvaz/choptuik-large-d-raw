import resource, subprocess, sys
r = subprocess.call(sys.argv[1:])
print("peak RSS MB", resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024, file=sys.stderr); sys.exit(r)
