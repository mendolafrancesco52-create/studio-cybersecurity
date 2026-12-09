# helper compatto: Q(livello, domanda, "giusta|errata|errata|errata", spiegazione) ; T(livello, affermazione, vero?, spiegazione)
def Q(l,q,o,x):
    a=[s.strip() for s in o.split('|')]; assert len(a)==4,(q,o)
    return (l,(q,a,0,x))
def T(l,s,v,x): return (l,(s,v,x))
