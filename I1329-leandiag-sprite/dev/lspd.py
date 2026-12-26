#!/usr/bin/env python3
"""Lean server daemon. Usage: lspd.py (runs forever). Touch dev/go to re-check dev/Dev.lean; result in dev/result.txt, marker dev/done."""
import subprocess, json, os, sys, threading, time, queue
HOME=os.path.expanduser('~')
LEAN_DIR=HOME+'/wleandiag/lean'
DEV=HOME+'/outleandiag/dev/Dev.lean'
GO=HOME+'/outleandiag/dev/go'
DONE=HOME+'/outleandiag/dev/done'
RES=HOME+'/outleandiag/dev/result.txt'
LOG=HOME+'/outleandiag/dev/lspd.log'
env=dict(os.environ); env['PATH']='/home/sprite/.elan/toolchains/leanprover--lean4---v4.34.1/bin:'+env['PATH']
env['LEAN_NUM_THREADS']='2'; env['LD_PRELOAD']=HOME+'/outleandiag/dev/libmlockmmap.so'
env['LEAN_PATH']=open(HOME+'/outleandiag/dev/leanpath.txt').read().split('\n')[0]
p=subprocess.Popen(['nice','-n','10','/home/sprite/.elan/toolchains/leanprover--lean4---v4.34.1/bin/lean','--server'],cwd=HOME+'/outleandiag/dev',stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=open(LOG,'ab'),env=env)
q=queue.Queue()
def reader():
    f=p.stdout
    while True:
        hdr={}
        while True:
            line=f.readline()
            if not line: q.put(None); return
            line=line.decode().strip()
            if line=='' : break
            k,v=line.split(':',1); hdr[k.strip()]=v.strip()
        n=int(hdr['Content-Length']); body=f.read(n)
        q.put(json.loads(body))
threading.Thread(target=reader,daemon=True).start()
def send(obj):
    b=json.dumps(obj).encode()
    p.stdin.write(b'Content-Length: %d\r\n\r\n'%len(b)+b); p.stdin.flush()
nid=[0]
def request(method,params):
    nid[0]+=1; send({'jsonrpc':'2.0','id':nid[0],'method':method,'params':params}); return nid[0]
def notify(method,params): send({'jsonrpc':'2.0','method':method,'params':params})
uri='file://'+DEV
state={'diags':[],'progress':None,'last':time.time(),'version':0,'diagversion':-1}
def dump(diags, ver):
    out=[]
    for d in diags:
        r=d['range']['start']
        sev={1:'error',2:'warning',3:'info',4:'hint'}.get(d.get('severity'),'?')
        out.append(f"{sev} {r['line']+1}:{r['character']}: {d['message']}")
    with open(HOME+'/outleandiag/dev/partial.txt','w') as f:
        f.write(f'version {ver} diagnostics {len(out)} (partial)\n'+'\n\n'.join(out)+'\n')

def pump(timeout=1.0):
    try: m=q.get(timeout=timeout)
    except queue.Empty: return False
    if m is None: print('server closed',file=open(LOG,'a')); sys.exit(1)
    state['last']=time.time()
    if 'method' in m and 'id' in m:
        send({'jsonrpc':'2.0','id':m['id'],'result':None}); return True
    meth=m.get('method')
    if meth=='textDocument/publishDiagnostics' and m['params']['uri']==uri:
        state['diags']=m['params']['diagnostics']; state['diagversion']=m['params'].get('version',-1)
        dump(state['diags'], state['diagversion'])
    elif meth=='$/lean/fileProgress':
        state['progress']=m['params']['processing']
    return True
rid=request('initialize',{'processId':os.getpid(),'rootUri':'file://'+LEAN_DIR,'capabilities':{'window':{'workDoneProgress':True}},'workspaceFolders':[{'uri':'file://'+LEAN_DIR,'name':'lean'}]})
while True:
    m=q.get()
    if m is None: sys.exit(1)
    if m.get('id')==rid: break
notify('initialized',{})
def check():
    text=open(DEV).read()
    state['version']+=1; v=state['version']
    state['progress']=None; state['diags']=[]
    if v==1:
        notify('textDocument/didOpen',{'textDocument':{'uri':uri,'languageId':'lean4','version':v,'text':text}})
    else:
        notify('textDocument/didChange',{'textDocument':{'uri':uri,'version':v},'contentChanges':[{'text':text}]})
    t0=time.time()
    # wait until progress empty and quiet
    seen_nonempty=False
    while True:
        pump(1.0)
        pr=state['progress']
        if pr: seen_nonempty=True
        if pr is not None and len(pr)==0 and (seen_nonempty or time.time()-t0>20) and time.time()-state['last']>2.0 and state['diagversion']==v: break
        if pr is not None and len(pr)==0 and time.time()-state['last']>10.0: break
        with open(HOME+'/outleandiag/dev/status.txt','w') as f: f.write(f'v{v} elapsed {int(time.time()-t0)}s progress={None if pr is None else len(pr)}\n')
    out=[]
    for d in state['diags']:
        r=d['range']['start']
        sev={1:'error',2:'warning',3:'info',4:'hint'}.get(d.get('severity'),'?')
        out.append(f"{sev} {r['line']+1}:{r['character']}: {d['message']}")
    with open(RES,'w') as f:
        f.write(f'version {v} elapsed {int(time.time()-t0)}s diagnostics {len(out)}\n'+'\n\n'.join(out)+'\n')
    open(DONE,'w').write(str(v))
print('ready',file=open(LOG,'a'))
open(DONE,'w').write('0')
while True:
    pump(1.0)
    if os.path.exists(GO):
        os.remove(GO)
        check()
