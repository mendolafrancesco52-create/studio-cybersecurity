import json,sys,hashlib
n=int(sys.argv[1]);b=json.load(open(f'../content/libro{n}.json'))
for ci,c in enumerate(b['chapters'],1):
    for q in c['quiz']:
        o=q['o']
        if len(o)!=4: continue
        r=o[q['a']];d=[len(x) for j,x in enumerate(o) if j!=q['a']]
        if len(r)>=25 and len(r)>2*max(d):
            print(hashlib.md5(q['q'].encode()).hexdigest()[:6],'|',q['q'],'=>',r,'|',' / '.join(x for j,x in enumerate(o) if j!=q['a']))
