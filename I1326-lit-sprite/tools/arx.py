import sys,re,urllib.request,json,time
ids=sys.argv[1:]
for i in ids:
    t=urllib.request.urlopen('https://export.arxiv.org/api/query?id_list='+i,timeout=40).read().decode()
    e=t.split('<entry>')[1]
    ti=re.sub(r'\s+',' ',re.search(r'<title>(.*?)</title>',e,re.S).group(1)).strip()
    au=re.findall(r'<name>(.*?)</name>',e)
    jr=re.search(r'<arxiv:journal_ref[^>]*>(.*?)</arxiv:journal_ref>',e,re.S)
    doi=re.search(r'<arxiv:doi[^>]*>(.*?)</arxiv:doi>',e,re.S)
    pub=re.search(r'<published>(.*?)</published>',e).group(1)[:10]
    cr=''
    d=doi.group(1) if doi else None
    if d:
        try:
            j=json.load(urllib.request.urlopen('https://api.crossref.org/works/'+d,timeout=40))['message']
            cr=f"CR: {j.get('container-title',[''])[0]} {j.get('volume','')} {j.get('page',j.get('article-number',''))} ({j.get('issued',{}).get('date-parts',[['']])[0][0]}) | {j['title'][0][:90]}"
        except Exception as x: cr='CR err'
    print(f"{i} | {'; '.join(au[:5])}{'...' if len(au)>5 else ''} ({len(au)} au) | {ti} | arXiv jr: {jr.group(1) if jr else '-'} | doi {d} | {pub} | {cr}")
    time.sleep(1)
