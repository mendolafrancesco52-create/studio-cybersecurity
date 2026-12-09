#!/usr/bin/env python3
"""Crea content/libroN.json (e aggiorna content/books.json) da src/libro_N/.
Uso:  python3 make_book.py N "Titolo breve"
Passi per aggiungere un libro nuovo:
  1) python3 pdf2md.py Libro_N_xxx.pdf src/libro_N
  2) python3 make_book.py N "Titolo breve"
  3) copiare content/ e index.html su artifact e repo.
Le lezioni, le esercitazioni e il glossario vengono dal PDF. Il glossario usa l'appendice del libro e le definizioni
in elenco del testo; il ripasso e i quiz sono generati in automatico da queste definizioni (livelli: Facile = significato,
Medio = dal significato al termine, Difficile = riconoscere l'affermazione sbagliata). Se esiste sorgenti/quiz_extra_libroN.py
(variabile EXTRA = {n_capitolo: [domande...]}) le sue domande scritte a mano vengono aggiunte (formato come libro2_a.py).
"""
import json, re, sys, os, random
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)

def blocks(text):
    out, lines, i = [], text.strip("\n").split("\n"), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("```"):
            j = i + 1; code = []
            while j < len(lines) and not lines[j].startswith("```"):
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

def clean(s): return re.sub(r"\*+", "", s).strip()
def short(d, n=150):
    d = d.strip().rstrip(";")
    if len(d) <= n: return d.rstrip(".") + "."
    m = re.match(r"^(.{40,%d}?[.!?])(\s|$)" % n, d)
    return m.group(1) if m else None   # definizione troppo lunga senza una frase completa: scartata (mai troncata)

STOP = {'limiti','tutte insieme','attiva','passiva','falliti per ora','vantaggi','svantaggi','quando','perché','come','cosa'}
BAD_TERM = re.compile(r"^(regola|risultat|dati$|esempio|per |passo|fase|punto|nota|attenzione|errore|output|comando|tabella|figura|obiettivo)", re.I)
def words(x): return set(re.findall(r"\w{4,}", x.lower()))
def sim(a, b):
    wa, wb = words(a), words(b)
    return len(wa & wb) / max(1, min(len(wa), len(wb)))
def good_items(items):
    out = []
    for t, d in items:
        if BAD_TERM.match(t) or not t[0].isupper() and not t[0].isdigit() or t.lower() in STOP or len(t) > 45 or len(d) < 20 or "(" in t and len(t) > 30: continue
        tl = t.lower()
        if any(tl in o[0].lower() or o[0].lower() in tl for o in out): continue
        if any(sim(d, o[1]) > 0.5 for o in out): continue
        out.append((t, d))
    return out

def defs_from_text(text):
    out = []
    for t, d in re.findall(r"^- \*\*([^*\n]{2,60})\*\*\s*[:–-]\s*(.{25,})$", text, flags=re.M):
        d = clean(d)
        if "`" in t: continue
        sd = short(d)
        if not sd or "..." in sd or "…" in sd: continue
        out.append((clean(t), sd))
    return out

def appendix_terms(app):
    out = []
    for t, d in re.findall(r"^- \*\*([^*\n]{2,60})\*\*\s*[:–-]\s*(.{15,})$", app, flags=re.M):
        sd = short(clean(d))
        if not sd or "..." in sd or "…" in sd: continue
        out.append((clean(t), sd))
    return out

def make(n, title):
    d = os.path.join(here, "src", f"libro_{n}")
    src = open(os.path.join(d, "libro.md")).read()
    intro = open(os.path.join(d, "intro.txt")).read().strip()
    app = open(os.path.join(d, "appendice.md")).read() if os.path.exists(os.path.join(d, "appendice.md")) else ""
    appx = appendix_terms(app)
    chapters = []
    raw = []
    for part in re.split(r"^# (?=Capitolo \d+:)", src, flags=re.M)[1:]:
        head, body = part.split("\n", 1)
        cn = int(re.match(r"Capitolo (\d+)", head).group(1))
        ctitle = head.split(": ", 1)[1].strip()
        mt = re.match(r"\s*\*\*(.+?)\*\*\s*\n", body)   # titolo andato a capo nel PDF: "**continuare**" sulla riga dopo
        if mt: ctitle += " " + mt.group(1).strip(); body = body[mt.end():]
        secs = re.split(r"^## ", body, flags=re.M)[1:]
        goal, cards = "", []
        for s in secs:
            h, b = s.split("\n", 1); h = h.strip()
            b = re.sub(r"\n(Scrivi le risposte|Le risposte sono|Quando hai risposto)[^\n]*", "", b)
            if h.startswith("Obiettivo"): goal = b.strip(); continue
            if h.startswith("Verifica"): continue
            kind = "pratica" if "Esercizi" in h else "teoria"
            cards.append({"h": re.sub(r"^\d+\.\d+ ", "", h), "kind": kind, "b": blocks(b)})
        raw.append((cn, ctitle, goal, cards, body))
    # glossario: definizioni del testo + termini dell'appendice assegnati al capitolo dove compaiono per primi
    first = {}
    for t, dd in appx:
        key = re.sub(r"\s*\(.*?\)", "", t).split("/")[0].strip().lower()
        for cn, ct, g, cards, body in raw:
            if re.search(r"(?<![\w])" + re.escape(key) + r"(?![\w])", body.lower()):
                first[t] = cn; break
    rng = random.Random(1000 + n)
    book_pool = {}
    for cn, ct, g, cards, body in raw:
        items = good_items(defs_from_text(body))
        seen = {t.lower() for t, _ in items}
        for t, dd in good_items(appx):
            if first.get(t) == cn and t.lower() not in seen:
                items.append((t, dd)); seen.add(t.lower())
        items = good_items(items)
        book_pool[cn] = items
    allitems = [it for v in book_pool.values() for it in v]
    for cn, ct, g, cards, body in raw:
        items = book_pool[cn][:14]
        if len(items) < 8:  # pochi termini: integra con altri del libro (indicando che sono di altri capitoli)
            extra = [it for it in allitems if it not in items]
            rng.shuffle(extra); items += extra[:8 - len(items)]
        quiz = []
        def others(k, field):
            pool = [it for it in book_pool[cn] if it != items[k]] or []
            rest = [it for it in allitems if it != items[k] and it not in pool]
            rng.shuffle(pool); rng.shuffle(rest)
            pick = []
            for it in pool + rest:
                if it[field].lower() != items[k][field].lower() and it[field] not in [p[field] for p in pick] and sim(it[field], items[k][field]) < 0.34 and all(sim(it[field], p[field]) < 0.5 for p in pick): pick.append(it)
                if len(pick) == 3: break
            return pick
        for k, (t, dd) in enumerate(items):
            o = others(k, 1)
            if len(o) == 3:
                quiz.append({"q": f"Che cosa significa «{t}»?", "o": [dd] + [x[1] for x in o], "a": 0, "x": f"{t}: {dd}", "l": 0})
            o = others(k, 0)
            if len(o) == 3:
                quiz.append({"q": f"Quale termine corrisponde a questa descrizione? «{dd}»", "o": [t] + [x[0] for x in o], "a": 0, "x": f"{t}: {dd}", "l": 1})
            w = [it for it in items if it != (t, dd) and sim(it[1], dd) < 0.3]; rng.shuffle(w)
            if w:
                quiz.append({"q": "Vero o falso? " + f"{t}: {dd}", "o": ["Vero", "Falso"], "a": 0, "x": f"Esatto: {t}: {dd}", "l": 0})
                quiz.append({"q": "Vero o falso? " + f"{t}: {short(w[0][1])}", "o": ["Vero", "Falso"], "a": 1, "x": f"No: {t} è {dd}", "l": 1})
        # difficile: quale affermazione è sbagliata (tre vere + una con definizione scambiata)
        if len(items) >= 4:
            for k, (t, dd) in enumerate(items):
                rest = [it for it in items if it[0] != t]; rng.shuffle(rest)
                other = next((it for it in rest if sim(it[1], dd) < 0.3), None)
                if other is None: continue
                truths = [it for it in rest if it is not other and sim(it[1], other[1]) < 0.4][:3]
                if len(truths) < 3: continue
                stm = [f"{g[0]}: {g[1]}" for g in truths]
                quiz.append({"q": "Quale di queste affermazioni è SBAGLIATA?", "o": [f"{t}: {other[1]}"] + stm, "a": 0, "x": f"Corretto: {t}: {dd}", "l": 2, "_k": k})
        # domande scritte a mano, se presenti
        try:
            m = __import__(f"quiz_extra_libro{n}")
            if getattr(m, "ONLY", False): quiz = []  # solo domande scritte a mano
            for it in m.EXTRA.get(cn, []):
                lvl, it2 = it if isinstance(it[0], int) else (1, it)
                q = ({"q": it2[0], "o": it2[1], "a": it2[2], "x": it2[3]} if len(it2) == 4 else
                     {"q": "Vero o falso? " + it2[0], "o": ["Vero", "Falso"], "a": 0 if it2[1] else 1, "x": it2[2]})
                q["l"] = lvl; quiz.append(q)
        except ImportError:
            pass
        seen, out = set(), []
        for q in quiz:
            if "_k" in q:
                q["q"] = f"Quale di queste affermazioni su «{items[q['_k']][0]}» e altri termini del capitolo è SBAGLIATA?"; del q["_k"]
            if q["q"] in seen: continue
            seen.add(q["q"]); out.append(q)
        gl = items[:12] if len(items) >= 1 else []
        chapters.append({
            "id": f"l{n}c{cn}", "n": cn, "title": ct, "goal": g, "cards": cards, "stuck": [], "quiz": out,
            "gloss": [{"t": t, "d": dd} for t, dd in gl],
            "flash": [{"id": f"l{n}c{cn}f{i}", "f": t, "b": dd} for i, (t, dd) in enumerate(gl[:6])],
        })
    book = {"id": f"libro{n}", "n": n, "title": title, "sub": "", "intro": intro, "chapters": chapters}
    json.dump(book, open(os.path.join(here, "..", "content", f"libro{n}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    # manifest
    mp = os.path.join(here, "..", "content", "books.json")
    man = json.load(open(mp)) if os.path.exists(mp) else []
    man = [b for b in man if b["n"] != n] + [{"id": f"libro{n}", "n": n, "title": title, "file": f"content/libro{n}.json", "chapters": [c["id"] for c in chapters]}]
    man.sort(key=lambda b: b["n"])
    json.dump(man, open(mp, "w"), ensure_ascii=False)
    for c in chapters:
        lv = {}
        for q in c["quiz"]: lv[q["l"]] = lv.get(q["l"], 0) + 1
        print(f"  cap {c['n']:2d} {len(c['cards'])} sezioni, {sum(1 for x in c['cards'] if x['kind']=='pratica')} pratica, quiz {len(c['quiz'])} {dict(sorted(lv.items()))}, glossario {len(c['gloss'])}")

if __name__ == "__main__":
    make(int(sys.argv[1]), sys.argv[2])
