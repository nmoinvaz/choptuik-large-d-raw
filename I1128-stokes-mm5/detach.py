import subprocess, sys
O = "/Users/nathan/Source/out-1128d"
p = subprocess.Popen(["/bin/sh", O + "/run.sh"] + sys.argv[1:], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL, start_new_session=True)
print(p.pid)
