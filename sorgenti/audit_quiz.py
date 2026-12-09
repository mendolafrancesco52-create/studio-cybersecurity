#!/usr/bin/env python3
"""Controlli strutturali su tutti i quiz: uso  python3 audit_quiz.py [--fix]"""
import json, re, glob, os, collections, sys
here = os.path.dirname(os.path.abspath(__file__))
def norm(s): return re.sub(r"[^a-z0-9àèéìòù ]", "", s.lower()).strip()
def toks(s): return set(w for w in norm(s).split() if len(w) > 3)
def sim(a, b):
    A, B = toks(a), toks(b)
    return len(A & B) / max(1, len(A | B))
tot = collections.Counter(); issues = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(here, "..", "content", "libro*.json")), key=lambda x: int(re.findall(r"\d+", os.path.basename(x))[0])):
    b = json.load(open(f))
    for c in b["chapters"]:
        qs = c["quiz"]; seen = {}
        for i, q in enumerate(qs):
            tot["domande"] += 1
            tag = (b["n"], c["n"], i)
            o = q["o"]
            if not isinstance(q.get("a"), int) or not (0 <= q["a"] < len(o)): issues["indice risposta"].append(tag); continue
            if len(o) not in (2, 4): issues["numero opzioni"].append(tag)
            if len(set(norm(x) for x in o)) != len(o): issues["opzioni duplicate"].append(tag)
            if any(not x.strip() for x in o) or not q["q"].strip(): issues["vuoto"].append(tag)
            if not q.get("x", "").strip(): issues["senza spiegazione"].append(tag)
            if q.get("l") not in (0, 1, 2): issues["livello"].append(tag)
            k = norm(q["q"]) + "|" + norm(o[q["a"]])
            if k in seen: issues["duplicata identica"].append((tag, seen[k]))
            seen[k] = tag
            # una stessa domanda con risposte diverse
            if len(o) == 4:
                right = o[q["a"]]
                for j, x in enumerate(o):
                    if j != q["a"] and sim(x, right) > 0.85 and len(toks(x)) > 4: issues["distrattore quasi uguale alla risposta"].append(tag); break
                if norm(right) and norm(right) in norm(q["q"]) and len(norm(right)) > 12: issues["risposta nel testo della domanda"].append(tag)
        # domande quasi duplicate (stesso testo domanda, per i non-TF)
        qq = collections.defaultdict(list)
        for i, q in enumerate(qs):
            if len(q["o"]) == 4: qq[norm(q["q"])].append(i)
        for k, v in qq.items():
            if len(v) > 1:
                ans = set(norm(qs[i]["o"][qs[i]["a"]]) for i in v)
                issues["stessa domanda, risposte diverse" if len(ans) > 1 else "stessa domanda ripetuta"].append((b["n"], c["n"], v))
print("domande controllate:", tot["domande"])
for k, v in issues.items(): print(f"{k}: {len(v)}  es. {v[:3]}")
if not issues: print("nessun problema strutturale")
