#!/usr/bin/env python3
"""Sostituisce alternative troppo corte/generiche con altre plausibili, per domande indicate per testo.
Idempotente. Uso: python3 patch_distr.py (dopo make_book/quiz_postfix). PATCH[(libro, testo domanda)] = (d1,d2,d3)"""
import json, os, hashlib
here = os.path.dirname(os.path.abspath(__file__))
PATCH = {}
def P(n, q, *d): assert len(d) == 3; PATCH[(n, q)] = d
exec(open(os.path.join(here,'patch_b1.py'),encoding='utf-8').read())
exec(open(os.path.join(here,'patch_b2.py'),encoding='utf-8').read())
exec(open(os.path.join(here,'patch_b3.py'),encoding='utf-8').read())
exec(open(os.path.join(here,'patch_b17.py'),encoding='utf-8').read())
import glob
for _f in sorted(glob.glob(os.path.join(here,'patch_b[0-9]*.py'))):
    if os.path.basename(_f) not in ('patch_b1.py','patch_b2.py','patch_b3.py','patch_b17.py'): exec(open(_f,encoding='utf-8').read())
done = 0; seen = set()
for n in sorted({k[0] for k in PATCH}):
    f = os.path.join(here, "..", "content", f"libro{n}.json"); b = json.load(open(f))
    for c in b["chapters"]:
        for q in c["quiz"]:
            k = (n, q["q"])
            if k not in PATCH: k = (n, hashlib.md5(q["q"].encode()).hexdigest()[:6])
            if k in PATCH and len(q["o"]) == 4:
                r = q["o"][q["a"]]; d = list(PATCH[k]); new = []
                for j in range(4): new.append(r if j == q["a"] else d.pop(0))
                q["o"] = new; done += 1; seen.add(k)
    json.dump(b, open(f, "w"), ensure_ascii=False, separators=(",", ":"))
print("patch applicate:", done, "su", len(PATCH), "non trovate:", [k for k in PATCH if k not in seen][:5])

# --- passo finale: toglie le alternative che ripetono (o parafrasano) la risposta giusta, rimettendo le originali ---
import difflib
_orig = json.load(open(os.path.join(here, "orig_wrongs.json"), encoding="utf-8"))
def _sim(a, b): return difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()
fixed = 0
for n in sorted({k[0] for k in PATCH}):
    if n < 9 or str(n) not in _orig: continue
    f = os.path.join(here, "..", "content", f"libro{n}.json"); b = json.load(open(f))
    for c in b["chapters"]:
        for q in c["quiz"]:
            k = (n, q["q"])
            if k not in PATCH: k = (n, hashlib.md5(q["q"].encode()).hexdigest()[:6])
            if k not in PATCH or len(q["o"]) != 4: continue
            r = q["o"][q["a"]]
            bad = [j for j, o in enumerate(q["o"]) if j != q["a"] and _sim(r, o) >= 0.5]
            if not bad: continue
            cands = [o for ws in _orig[str(n)].get(q["q"], []) for o in ws if _sim(r, o) < 0.5 and o not in q["o"]]
            cands.sort(key=len, reverse=True)
            for j in bad:
                rest = [x for i, x in enumerate(q["o"]) if i != j]
                for o in list(cands):
                    if all(_sim(o, x) < 0.6 for x in rest): q["o"][j] = o; cands.remove(o); fixed += 1; break
                else:
                    if _sim(r, q["o"][j]) >= 0.8 and cands: q["o"][j] = cands.pop(0); fixed += 1
    json.dump(b, open(f, "w"), ensure_ascii=False, separators=(",", ":"))
print("alternative simili alla giusta rimesse a posto:", fixed)

# --- guardia: domande con lo stesso testo ma risposte giuste diverse non si toccano con le patch per testo/sid, si rimettono le originali ---
def _conflicts(b):
    g = {}
    for c in b["chapters"]:
        for q in c["quiz"]: g.setdefault(q["q"], set()).add(q["o"][q["a"]])
    return {k for k, v in g.items() if len(v) > 1}
_orig0 = json.load(open(os.path.join(here, "orig_wrongs.json"), encoding="utf-8"))
restored = 0
for n in sorted({k[0] for k in PATCH}):
    if str(n) not in _orig0: continue
    f = os.path.join(here, "..", "content", f"libro{n}.json"); b = json.load(open(f)); cf = _conflicts(b); idx = {}
    for c in b["chapters"]:
        for q in c["quiz"]:
            if q["q"] in cf:
                i = idx.get(q["q"], 0); idx[q["q"]] = i + 1
                lst = _orig0[str(n)].get(q["q"], [])
                if i < len(lst) and len(q["o"]) == 4:
                    w = list(lst[i]); r = q["o"][q["a"]]
                    q["o"] = [r if j == q["a"] else w.pop(0) for j in range(4)]; restored += 1
    json.dump(b, open(f, "w"), ensure_ascii=False, separators=(",", ":"))
print("domande con testo uguale e risposte diverse, alternative originali rimesse:", restored)
