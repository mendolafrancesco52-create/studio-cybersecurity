#!/usr/bin/env python3
"""Sostituisce alternative troppo corte/generiche con altre plausibili, per domande indicate per testo.
Idempotente. Uso: python3 patch_distr.py (dopo make_book/quiz_postfix). PATCH[(libro, testo domanda)] = (d1,d2,d3)"""
import json, os
here = os.path.dirname(os.path.abspath(__file__))
PATCH = {}
def P(n, q, *d): assert len(d) == 3; PATCH[(n, q)] = d
exec(open(os.path.join(here,'patch_b1.py'),encoding='utf-8').read())
exec(open(os.path.join(here,'patch_b2.py'),encoding='utf-8').read())
exec(open(os.path.join(here,'patch_b3.py'),encoding='utf-8').read())
exec(open(os.path.join(here,'patch_b17.py'),encoding='utf-8').read())
done = 0; seen = set()
for n in sorted({k[0] for k in PATCH}):
    f = os.path.join(here, "..", "content", f"libro{n}.json"); b = json.load(open(f))
    for c in b["chapters"]:
        for q in c["quiz"]:
            k = (n, q["q"])
            if k in PATCH and len(q["o"]) == 4:
                r = q["o"][q["a"]]; d = list(PATCH[k]); new = []
                for j in range(4): new.append(r if j == q["a"] else d.pop(0))
                q["o"] = new; done += 1; seen.add(k)
    json.dump(b, open(f, "w"), ensure_ascii=False, separators=(",", ":"))
print("patch applicate:", done, "su", len(PATCH), "non trovate:", [k for k in PATCH if k not in seen][:5])
