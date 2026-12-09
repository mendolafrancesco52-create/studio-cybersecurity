import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from libro2_a import C as CA
from libro2_b import C as CB
C = {**CA, **CB}
here = os.path.dirname(__file__)
src = open(os.path.join(here, "src/libro2.md")).read()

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


def tf(items):
    return [{"q": "Vero o falso? " + t, "o": ["Vero", "Falso"], "a": 0 if v else 1, "x": x} for t, v, x in items]
def mc(items):
    return [{"q": q, "o": o, "a": a, "x": x} for q, o, a, x in items]

chapters = []
for part in re.split(r"^# (?=Capitolo \d+:)", src, flags=re.M)[1:]:
    head, body = part.split("\n", 1)
    n = int(re.match(r"Capitolo (\d+)", head).group(1))
    title = head.split(": ", 1)[1].strip()
    secs = re.split(r"^## ", body, flags=re.M)[1:]
    goal, cards = "", []
    for s in secs:
        h, b = s.split("\n", 1)
        h = h.strip()
        b = re.sub(r"\n(Scrivi le risposte su un foglio)[^\n]*", "", b)
        if h.startswith("Obiettivo"):
            goal = b.strip(); continue
        if h.startswith("Verifica"):
            continue
        kind = "pratica" if "Esercizio" in h else "teoria"
        cards.append({"h": re.sub(r"^\d+\.\d+ ", "", h), "kind": kind, "b": blocks(b)})
    e = C[n]
    quiz = []
    for lv, (m_, t_) in enumerate([("e", "et"), ("m", "mt"), ("h", "ht")]):
        for q in mc(e[m_]) + tf(e[t_]):
            q["l"] = lv
            quiz.append(q)
    seen, out = set(), []
    for q in quiz:
        if q["q"] not in seen:
            seen.add(q["q"]); out.append(q)
    chapters.append({
        "id": f"l2c{n}", "n": n, "title": title, "goal": goal, "cards": cards,
        "stuck": e["stuck"], "quiz": out,
        "gloss": [{"t": t, "d": d} for t, d in e["gloss"]],
        "flash": [{"id": f"l2c{n}f{i}", "f": f, "b": bb} for i, (f, bb) in enumerate(e["cards"])],
    })

book = {"id": "libro2", "n": 2, "title": "Linux", "sub": "Dal terminale ai permessi, ai servizi e agli script", "chapters": chapters}
json.dump(book, open(os.path.join(here, "..", "content", "libro2.json"), "w"), ensure_ascii=False, separators=(",", ":"))
for c in chapters:
    lv = {}
    for q in c["quiz"]:
        lv[q["l"]] = lv.get(q["l"], 0) + 1
    print(c["n"], c["title"], len(c["cards"]), "cards", len(c["quiz"]), lv, len(c["gloss"]), "gloss", [x["kind"] for x in c["cards"]].count("pratica"), "pratica")
