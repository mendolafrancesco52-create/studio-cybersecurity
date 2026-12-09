import sys,importlib,re
m=importlib.import_module(sys.argv[1]);bad=[];t=0
for ch,qs in m.EXTRA.items():
    for i,(l,q) in enumerate(qs):
        if len(q)==4:
            t+=1;o=q[1];a=len(o[0]);d=[len(x) for x in o[1:]]
            if a>1.25*max(d) or a>1.5*sum(d)/3: bad.append((ch,i+1,a,d))
print("squilibrate",len(bad),"su",t)
for b in bad[:int(sys.argv[2]) if len(sys.argv)>2 else 12]: print(b)
