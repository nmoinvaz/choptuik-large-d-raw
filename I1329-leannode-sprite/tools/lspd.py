#!/usr/bin/env python3
# Persistent Lean server: keeps one worker with the imports loaded; checks a file on request over a unix socket.
import json, os, subprocess, sys, socket, threading, time, queue
LEAN = os.path.expanduser('~/wleannode/lean')
SOCK = os.path.expanduser('~/outleannode/tools/lspd.sock')
env = dict(os.environ)
env['PATH'] = os.path.expanduser('~/.elan/bin') + ':' + env['PATH']
env['LEAN_NUM_THREADS'] = '2'
p = subprocess.Popen(['nice','-n','10','lake','env','lean','--server'], cwd=LEAN, env=env,
                     stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=open(os.path.expanduser('~/outleannode/tools/lspd.err'),'w'))
msgs = queue.Queue()
def reader():
    f = p.stdout
    while True:
        hdr = b''
        while not hdr.endswith(b'\r\n\r\n'):
            c = f.read(1)
            if not c: msgs.put(None); return
            hdr += c
        n = int([l for l in hdr.decode().split('\r\n') if l.lower().startswith('content-length')][0].split(':')[1])
        body = f.read(n)
        msgs.put(json.loads(body))
threading.Thread(target=reader, daemon=True).start()
def send(o):
    b = json.dumps(o).encode()
    p.stdin.write(b'Content-Length: %d\r\n\r\n' % len(b) + b); p.stdin.flush()
send({'jsonrpc':'2.0','id':1,'method':'initialize','params':{'processId':os.getpid(),'rootUri':None,'capabilities':{}}})
while True:
    m = msgs.get()
    if m and m.get('id') == 1: break
send({'jsonrpc':'2.0','method':'initialized','params':{}})
version = 0
opened = {}
uri = 'file://' + LEAN + '/DSS/__dev.lean'
def check(path):
    global version
    text = open(path).read()
    version += 1
    if not opened.get(uri):
        send({'jsonrpc':'2.0','method':'textDocument/didOpen','params':{'textDocument':{'uri':uri,'languageId':'lean4','version':version,'text':text}}})
        opened[uri] = True
    else:
        send({'jsonrpc':'2.0','method':'textDocument/didChange','params':{'textDocument':{'uri':uri,'version':version},'contentChanges':[{'text':text}]}})
    diags = []
    busy = True
    t0 = time.time()
    while True:
        try:
            m = msgs.get(timeout=1800)
        except queue.Empty:
            return 'TIMEOUT'
        if m is None: return 'SERVER DIED'
        meth = m.get('method')
        if meth == 'textDocument/publishDiagnostics' and m['params']['uri'] == uri:
            if m['params'].get('version', version) == version:
                diags = m['params']['diagnostics']
        elif meth == '$/lean/fileProgress' and m['params']['textDocument']['uri'] == uri:
            if m['params']['textDocument'].get('version', version) == version and not m['params']['processing']:
                # drain briefly for the last diagnostics
                time.sleep(0.3)
                while True:
                    try: m2 = msgs.get_nowait()
                    except queue.Empty: break
                    if m2 and m2.get('method') == 'textDocument/publishDiagnostics' and m2['params']['uri'] == uri and m2['params'].get('version', version) == version:
                        diags = m2['params']['diagnostics']
                break
    out = []
    sev = {1:'error',2:'warning',3:'info',4:'hint'}
    for d in diags:
        r = d['range']['start']
        out.append('%d:%d: %s: %s' % (r['line']+1, r['character']+1, sev.get(d.get('severity'),'?'), d['message']))
    return '\n'.join(out) + '\n[done in %.1fs, %d diagnostics]' % (time.time()-t0, len(diags))
if os.path.exists(SOCK): os.unlink(SOCK)
s = socket.socket(socket.AF_UNIX); s.bind(SOCK); s.listen(1)
print('ready', flush=True)
while True:
    c, _ = s.accept()
    try:
        path = c.makefile().readline().strip()
    except Exception:
        continue
    try: res = check(path)
    except Exception as e: res = 'DAEMON ERROR %r' % (e,)
    try:
        c.sendall(res.encode()); c.close()
    except Exception:
        pass
