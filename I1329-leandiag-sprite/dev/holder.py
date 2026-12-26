import ctypes,os,subprocess,time,mmap
libc=ctypes.CDLL('libc.so.6',use_errno=True)
libc.mmap.restype=ctypes.c_void_p
libc.mmap.argtypes=[ctypes.c_void_p,ctypes.c_size_t,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_long]
libc.mlock.argtypes=[ctypes.c_void_p,ctypes.c_size_t]
held=set(); total=0; CAP=int(3.4e9)
log=open('/home/sprite/outleandiag/dev/holder.log','a')
while True:
    pids=subprocess.run(['pgrep','-x','lean'],capture_output=True,text=True).stdout.split()
    for p in pids:
        try: lines=open(f'/proc/{p}/maps').read().split('\n')
        except Exception: continue
        for l in lines:
            parts=l.split()
            if len(parts)>=6 and parts[5].endswith('.olean') and parts[5] not in held:
                path=parts[5]
                try:
                    sz=os.path.getsize(path)
                    if total+sz>CAP: continue
                    fd=os.open(path,os.O_RDONLY)
                    a=libc.mmap(None,sz,1,2,fd,0)   # PROT_READ, MAP_PRIVATE
                    os.close(fd)
                    if a in (None,ctypes.c_void_p(-1).value): continue
                    libc.mlock(a,sz)
                    held.add(path); total+=sz
                except Exception as e:
                    pass
    log.write(f'{time.strftime("%H:%M:%S")} held {len(held)} files {total/1e6:.0f} MB\n'); log.flush()
    time.sleep(15)
