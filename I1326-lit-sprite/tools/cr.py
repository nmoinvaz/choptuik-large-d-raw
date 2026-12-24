import sys,json,urllib.request,urllib.parse,time
for q in sys.argv[1:]:
    u='https://api.crossref.org/works?rows=2&select=title,author,container-title,volume,page,article-number,issued,DOI&query.bibliographic='+urllib.parse.quote(q)
    try: items=json.load(urllib.request.urlopen(u,timeout=40))['message']['items']
    except Exception as x: print(q,'ERR',x); continue
    for j in items[:2]:
        a=[(x.get('family') or x.get('name','?')) for x in j.get('author',[])][:5]
        print(f"Q[{q[:50]}] -> {j['title'][0][:80]} | {', '.join(a)} | {j.get('container-title',[''])[0]} {j.get('volume','')} {j.get('page',j.get('article-number',''))} ({j.get('issued',{}).get('date-parts',[['']])[0][0]}) | {j['DOI']}")
    time.sleep(1)
