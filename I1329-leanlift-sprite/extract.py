import re,json
o=json.load(open('/home/sprite/outleanlift/thms.json'))
res={}
for f,names in o:
    txt=open(f'/home/sprite/wleanlift/lean/DSS/{f}.lean').read()
    for full in names:
        short=full.rsplit('.',1)[1]
        m=re.search(r'^(?:/--.*?-/\n)?(theorem|lemma) '+re.escape(short)+r'\b',txt,re.M|re.S)
        i=txt.index(m.group(0)) if m else None
        # find 'theorem short'
        i=re.search(r'^theorem '+re.escape(short)+r'\b',txt,re.M).start()
        # end: next blank line followed by non-indented decl
        j=re.search(r'\n\n(?=(?:/--|theorem|def|section|end|/-!|namespace|open|variable|set_option|noncomputable|@\[))',txt[i:])
        body=txt[i:i+j.start()] if j else txt[i:]
        res[full]=(f,body)
json.dump(res,open('/home/sprite/outleanlift/bodies.json','w'))
for full,(f,b) in res.items():
    st=b.split(':= by')[0] if ':= by' in b else b.split(':=')[0]
    print('##',full); print(st.strip()[:700])
