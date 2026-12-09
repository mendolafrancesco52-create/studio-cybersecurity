import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from extra_libro1 import EXTRA
from extra2_libro1 import GLOSS, TF
from extra3_libro1 import MC as MC3, TF as TF3
from extra4_libro1 import MC4, TF4
from extra5_libro1 import MC5, TF5
from extra6_libro1 import X
from extra6b_libro1 import Y
XX = {**X, **Y}

src = open(os.path.join(os.path.dirname(__file__), "src/libro1.md")).read()

def blocks(text):
    out, lines, i = [], text.strip("\n").split("\n"), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            j = i + 1; code = []
            while not lines[j].startswith("```"):
                code.append(lines[j]); j += 1
            out.append({"t": "code", "s": "\n".join(code)}); i = j + 1; continue
        if re.match(r"^(- |\d+\. )", l):
            ordered = bool(re.match(r"^\d+\. ", l)); items = []
            start = int(l.split(".")[0]) if ordered else 1
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i])); i += 1
            out.append({"t": "ol" if ordered else "ul", "items": items, "start": start}); continue
        if l.strip():
            out.append({"t": "p", "s": l.strip()})
        i += 1
    return out

chapters = []
for part in re.split(r"^# ", src, flags=re.M)[1:]:
    head, body = part.split("\n", 1)
    n = int(re.match(r"Capitolo (\d+)", head).group(1))
    title = head.split(": ", 1)[1].strip()
    secs = re.split(r"^## ", body, flags=re.M)[1:]
    goal, cards = "", []
    for s in secs:
        h, b = s.split("\n", 1)
        h = h.strip()
        b = re.sub(r"\n(Le risposte sono nel testo\.|Quando hai risposto|Mandami le tue risposte)[^\n]*", "", b)
        if h.startswith("Obiettivo"):
            goal = b.strip(); continue
        if h.startswith("Verifica"):
            continue
        kind = "pratica" if "Esercizio" in h else "teoria"
        if h.startswith("Conclusione"):
            kind = "teoria"
        cards.append({"h": re.sub(r"^\d+\.\d+ ", "", h), "kind": kind, "b": blocks(b)})
    e = EXTRA[n]
    chapters.append({
        "id": f"l1c{n}", "n": n, "title": title, "goal": goal, "cards": cards,
        "stuck": e["stuck"],
        "quiz": [{"q": q, "o": o, "a": a, "x": x} for q, o, a, x in e["quiz"]] + [{"q": "Vero o falso? " + t, "o": ["Vero", "Falso"], "a": 0 if v else 1, "x": x} for t, v, x in TF[n]] + [{"q": q, "o": o, "a": a, "x": x} for q, o, a, x in MC3[n]] + [{"q": "Vero o falso? " + t, "o": ["Vero", "Falso"], "a": 0 if v else 1, "x": x} for t, v, x in TF3[n]] + [{"q": q, "o": o, "a": a, "x": x} for q, o, a, x in MC4[n]] + [{"q": "Vero o falso? " + t, "o": ["Vero", "Falso"], "a": 0 if v else 1, "x": x} for t, v, x in TF4[n]] + [{"q": q, "o": o, "a": a, "x": x} for q, o, a, x in MC5[n]] + [{"q": "Vero o falso? " + t, "o": ["Vero", "Falso"], "a": 0 if v else 1, "x": x} for t, v, x in TF5[n]],
        "gloss": [{"t": t, "d": d} for t, d in GLOSS[n]],
        "flash": [{"id": f"l1c{n}f{i}", "f": f, "b": b} for i, (f, b) in enumerate(e["cards"])],
    })

for c in chapters:  # livelli (0 facile, 1 medio, 2 difficile) e rimozione di eventuali duplicati
    n_old = 14
    n_mid = len(MC4[c["n"]]) + len(TF4[c["n"]])
    seen, out = set(), []
    for k, q in enumerate(c["quiz"]):
        if q["q"] in seen:
            continue
        seen.add(q["q"])
        q["l"] = 0 if k < n_old else (1 if k < n_old + n_mid else 2)
        out.append(q)
    c["quiz"] = out
def _new(c):
    x = XX[c["n"]]; have = {q["q"] for q in c["quiz"]}
    for lv, key in enumerate(["e", "m", "h"]):
        items = x[key] + (x["ht"] if key == "h" else [])
        for it in items:
            q = ({"q": it[0], "o": it[1], "a": it[2], "x": it[3]} if len(it) == 4 else
                 {"q": "Vero o falso? " + it[0], "o": ["Vero", "Falso"], "a": 0 if it[1] else 1, "x": it[2]})
            if q["q"] in have: continue
            have.add(q["q"]); q["l"] = lv; c["quiz"].append(q)
for c in chapters:
    _new(c)
book = {"id": "libro1", "n": 1, "title": "Reti", "sub": "Come viaggiano i dati, da casa tua a Internet", "chapters": chapters}
os.makedirs(os.path.join(os.path.dirname(__file__), "..", "content"), exist_ok=True)
json.dump(book, open(os.path.join(os.path.dirname(__file__), "..", "content", "libro1.json"), "w"), ensure_ascii=False, separators=(",", ":"))
print(len(chapters), sum(len(c["cards"]) for c in chapters), "cards")
for c in chapters: print(c["n"], c["title"], [x["h"] for x in c["cards"]])
