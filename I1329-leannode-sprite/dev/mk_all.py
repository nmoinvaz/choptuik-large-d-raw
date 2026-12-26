import re
def body(fn, ns):
    t = open(fn).read()
    i = t.index("namespace " + ns)
    t = t[i:]
    return t
hdr = "import DSS.EchoFreeCapstone\nimport DSS.EchoFreeZero\n\n"
cont = body('d.lean', 'DSS.EchoFreeCont').rstrip()
if not cont.endswith('end DSS.EchoFreeCont'): cont += '\n\nend DSS.EchoFreeCont\n'
flow = body('f.lean', 'DSS.EchoFreeFlow')
slow = body('s.lean', 'DSS.EchoFreeSlowCont')
u = body('u.lean', 'DSS.EchoFreeUnif')
v = open('v.lean').read()
v = v[v.index("/-- **The plane solution from a start"):]
v = v[:v.rindex("\nend\n\nend DSS.EchoFreeUnif")]
u = u[:u.rindex("\nend\n\nend DSS.EchoFreeUnif")]
tail = ""
for f in ['w0.lean','w1.lean','w2.lean','w3.lean','w4.lean','w5.lean','p1.lean','p2.lean','p3.lean','p4.lean','p5.lean','p6.lean','p7.lean','p8.lean','p9.lean','p10.lean','p11.lean','p12.lean','p13.lean','p14.lean']:
    try:
        x = open(f).read()
    except FileNotFoundError:
        continue
    x = x.replace("\nend\n\nend DSS.EchoFreeUnif","")
    tail += x + "\n"
out = hdr + cont + "\n" + flow + "\n" + slow + "\n" + u + "\n" + v + "\n" + tail + "\nend\n\nend DSS.EchoFreeUnif\n"
open('all.lean','w').write(out)
