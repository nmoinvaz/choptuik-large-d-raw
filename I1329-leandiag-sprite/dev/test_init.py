import subprocess, json, os, time, threading
HOME=os.path.expanduser('~')
env=dict(os.environ); env['PATH']=HOME+'/.elan/bin:'+env['PATH']
lp=open(HOME+'/outleandiag/dev/leanpath.txt').read().split('\n')[0]
env['LEAN_PATH']=lp
p=subprocess.Popen(['lean','--server'],cwd=HOME+'/wleandiag/lean',stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env)
def send(o):
    b=json.dumps(o).encode(); p.stdin.write(b'Content-Length: %d\r\n\r\n'%len(b)+b); p.stdin.flush()
send({'jsonrpc':'2.0','id':1,'method':'initialize','params':{'processId':os.getpid(),'rootUri':'file://'+HOME+'/wleandiag/lean','capabilities':{}}})
t0=time.time()
hdr=p.stdout.readline(); print(hdr, time.time()-t0)
p.stdout.readline()
n=int(hdr.decode().split(':')[1]); print(p.stdout.read(n)[:300])
p.kill()
