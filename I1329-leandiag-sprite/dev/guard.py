import os,time,subprocess,signal
while True:
    av=[int(l.split()[1]) for l in open('/proc/meminfo') if l.startswith('MemAvailable')][0]//1024
    if av<1500:
        out=subprocess.run(['pgrep','-x','lean'],capture_output=True,text=True).stdout.split()
        for p in out:
            try: os.kill(int(p),signal.SIGKILL)
            except Exception: pass
        open('/home/sprite/outleandiag/dev/guard.log','a').write(f'killed lean at avail {av} MB\n')
    time.sleep(3)
