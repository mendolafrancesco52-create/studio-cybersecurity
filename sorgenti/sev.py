import sys,importlib
m=importlib.import_module(sys.argv[1]); thr=float(sys.argv[2]) if len(sys.argv)>2 else 1.5
n=0;t=0
for ch,qs in m.E.items():
    for i,(l,q) in enumerate(qs):
        if len(q)==4:
            t+=1;o=q[1];a=len(o[0]);d=[len(x) for x in o[1:]]
            if a>=40 and a>thr*max(d):
                n+=1;print(f"({ch},{i}): "+o[0]+" || "+" | ".join(o[1:]))
print(n,"su",t)
