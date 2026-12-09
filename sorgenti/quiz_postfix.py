#!/usr/bin/env python3
"""Passo finale dopo ogni costruzione: toglie dai quiz le domande ambigue o duplicate. Idempotente.
Regole: (1) 'Quale termine corrisponde...' con un distrattore la cui definizione somiglia alla descrizione;
(2) 'Che cosa significa...' con un distrattore simile alla risposta; (3) vero/falso 'falso' troppo simile al vero;
(4) domande con lo stesso testo (preferendo di tenere quella scritta a mano, cioè senza « »)."""
import json, re, glob, os
here = os.path.dirname(os.path.abspath(__file__))
def norm(s): return re.sub(r"[^a-z0-9àèéìòù ]", "", s.lower()).strip()
def toks(s): return set(w for w in norm(s).split() if len(w) > 3)
def sim(a, b):
    A, B = toks(a), toks(b); return len(A & B) / max(1, len(A | B))
removed = 0
for f in sorted(glob.glob(os.path.join(here, "..", "content", "libro*.json"))):
    b = json.load(open(f)); gl = {}
    for c in b["chapters"]:
        for g in c["gloss"]: gl[norm(g["t"])] = g["d"]
    for c in b["chapters"]:
        keep = []
        for q in c["quiz"]:
            o, r, bad = q["o"], q["o"][q["a"]], False
            m = re.match(r"Quale termine corrisponde a questa descrizione\? «(.*)»", q["q"])
            if m and len(o) == 4:
                for j, x in enumerate(o):
                    d = gl.get(norm(x))
                    if j != q["a"] and d and sim(d, m.group(1)) > 0.3: bad = True
                    if j != q["a"] and (norm(x) in norm(r) or norm(r) in norm(x)): bad = True
            m = re.match(r"Che cosa significa «(.*)»\?", q["q"])
            if m and len(o) == 4 and any(j != q["a"] and sim(x, r) > 0.3 for j, x in enumerate(o)): bad = True
            m = re.match(r"Vero o falso\? (.*?): (.*)", q["q"])
            if m and o == ["Vero", "Falso"] and q["a"] == 1:
                d = gl.get(norm(m.group(1)))
                if d and sim(d, m.group(2)) > 0.3: bad = True
            if not bad: keep.append(q)
        groups = {}
        for q in keep: groups.setdefault((norm(q["q"]), len(q["o"])), []).append(q)
        final = []
        for q in keep:
            g = groups[(norm(q["q"]), len(q["o"]))]
            if len(g) > 1 and "«" in q["q"] and any("«" not in x["q"] for x in g): continue
            if len(g) > 1 and q is not g[0] and not any("«" in x["q"] for x in g): continue
            final.append(q)
        removed += len(c["quiz"]) - len(final); c["quiz"] = final
    json.dump(b, open(f, "w"), ensure_ascii=False, separators=(",", ":"))
print("domande tolte:", removed)
