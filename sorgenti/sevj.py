import json,sys
n=int(sys.argv[1]); thr=float(sys.argv[2]); b=json.load(open(f'../content/libro{n}.json')); k=t=0
for ci,c in enumerate(b['chapters'],1):
    for i,q in enumerate(c['quiz']):
        o=q['o']
        if len(o)!=4: continue
        t+=1; r=o[q['a']]; d=[len(x) for j,x in enumerate(o) if j!=q['a']]
        if len(r)>=40 and len(r)>thr*max(d):
            k+=1
            if len(sys.argv)>3: print(f"[{ci}] {q['q']} || {r} || "+" | ".join(x for j,x in enumerate(o) if j!=q['a']))
print(n,k,"su",t)
