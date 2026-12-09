#!/usr/bin/env python3
"""Converte il PDF di un libro (generato con lo stesso formato dei Libri 1-8) in:
   - un file Markdown dei capitoli (come src/libro1.md), 
   - un file intro (testo di 'Come usare questo libro'),
   - un file appendice (eventuale glossario finale).
Uso: python3 pdf2md.py libro.pdf cartella_output
"""
import re, sys, os, html, subprocess, tempfile
from xml.etree import ElementTree as ET

def run(pdf, outdir):
    os.makedirs(outdir, exist_ok=True)
    tmp = tempfile.mkdtemp()
    subprocess.run(["pdftohtml", "-xml", "-i", "-noframes", pdf, os.path.join(tmp, "b")], check=True, capture_output=True)
    root = ET.parse(os.path.join(tmp, "b.xml")).getroot()
    fonts = {f.get("id"): f.get("family") for f in root.iter("fontspec")}

    def inl(el):
        out = []
        def walk(e, st):
            if e.text: out.append((e.text, st))
            for ch in e:
                walk(ch, st + ch.tag if ch.tag in ("b", "i") else st)
                if ch.tail: out.append((ch.tail, st))
        walk(el, "")
        return out

    L = []
    for page in root.iter("page"):
        pn = int(page.get("number"))
        els = []
        for t in page.iter("text"):
            top = int(t.get("top"))
            if top > 1185: continue
            els.append((top, int(t.get("left")), int(t.get("width")), "Courier" in (fonts[t.get("font")] or ""), inl(t)))
        els.sort(key=lambda e: (e[0] // 6, e[1]))
        lines = []
        for e in els:
            if lines and abs(lines[-1][0] - e[0]) <= 6: lines[-1][1].append(e)
            else: lines.append((e[0], [e]))
        for top, es in lines:
            es.sort(key=lambda e: e[1])
            L.append(dict(pn=pn, top=top, left=es[0][1], es=es))

    def render(es):
        s = ""; prev_end = None
        for top, left, w, code, runs in es:
            txt = ""
            for t, st in runs:
                t = html.unescape(t)
                if code: txt += t
                elif "b" in st and "i" in st: txt += "***" + t + "***" if t.strip() else t
                elif "b" in st: txt += "**" + t.strip() + "**" if t.strip() else t
                elif "i" in st: txt += "*" + t + "*"
                else: txt += t
            if code: txt = "`" + txt.strip() + "`"
            if prev_end is not None and left - prev_end > 2 and not s.endswith(" "): s += " "
            s += txt; prev_end = left + w
        s = re.sub(r"`\s*`", "", s.replace("`` ", "` "))
        return s.strip()

    rows = []
    for l in L:
        es = l["es"]; allcode = all(e[3] for e in es)
        if allcode:
            txt = " " * 0 + "".join(html.unescape(t) for e in es for t, st in e[4])
            lead = (es[0][1] - 103) // 9
            txt = " " * max(0, lead) + txt
        else:
            txt = render(es)
        rows.append(dict(pn=l["pn"], top=l["top"], left=l["left"], code=allcode, text=txt))

    # inizio capitoli
    start = next(i for i, r in enumerate(rows) if re.match(r"^\*\*Capitolo 1:", r["text"]))
    pre = rows[:start]
    # intro: dalla riga 'Come usare questo libro' a 'Indice'
    intro_lines = []; on = False
    for r in pre:
        t = r["text"].replace("**", "")
        if t.startswith("Come usare questo libro"): on = True; continue
        if t.startswith("Indice"): break
        if on: intro_lines.append((r, t))
    intro = []
    for k, (r, t) in enumerate(intro_lines):
        if not t.strip(): continue
        if intro and k > 0 and abs(r["top"] - intro_lines[k - 1][0]["top"]) <= 30 and not r["code"]:
            intro[-1] += " " + t
        else:
            intro.append(t)
    open(os.path.join(outdir, "intro.txt"), "w").write("\n\n".join(intro) + "\n")

    blocks = []; prev = None
    for r in rows[start:]:
        t = r["text"]
        gap = (r["top"] - prev["top"]) if prev and prev["pn"] == r["pn"] else None
        newpar = gap is None or gap > 30
        if r["code"]:
            if blocks and blocks[-1][0] == "code" and ((gap is not None and gap <= 30) or (gap is None and prev and prev["code"])):
                blocks[-1][1].append(t)
            else: blocks.append(["code", [t]])
        else:
            plain = t.replace("**", "")
            if re.match(r"^\*\*Capitolo \d+:", t): blocks.append(["h1", plain])
            elif re.match(r"^\*\*(Obiettivo del capitolo|Verifica del capitolo|Appendice.*|Conclusione.*|\d+\.\d+ .*)\*\*$", t) and r["left"] == 103: blocks.append(["h2", plain])
            elif t.startswith("• "):
                if blocks and blocks[-1][0] == "ul" and gap is not None and gap <= 45: blocks[-1][1].append(t[2:])
                else: blocks.append(["ul", [t[2:]]])
            elif re.match(r"^\d+\. ", t) and r["left"] == 103 and (prev is None or newpar or prev["text"].endswith((".", ":", "?", "!"))):
                if blocks and blocks[-1][0] == "ol" and gap is not None and gap <= 60: blocks[-1][1].append(t)
                else: blocks.append(["ol", [t]])
            elif r["left"] > 103 and blocks and blocks[-1][0] in ("ul", "ol") and not prev["code"]:
                blocks[-1][1][-1] += " " + t
            elif blocks and blocks[-1][0] == "p" and not newpar: blocks[-1][1] += " " + t
            elif blocks and blocks[-1][0] == "p" and gap is None and not blocks[-1][1].endswith((".", ":", "?", "!", ")")): blocks[-1][1] += " " + t
            elif blocks and blocks[-1][0] in ("ul", "ol") and not newpar: blocks[-1][1][-1] += " " + t
            else: blocks.append(["p", t])
        prev = r
    out = []
    for k, v in blocks:
        if k == "h1": out.append("# " + v)
        elif k == "h2": out.append("## " + v)
        elif k == "code": out.append("```\n" + "\n".join(v) + "\n```")
        elif k == "ul": out.append("\n".join("- " + x for x in v))
        elif k == "ol": out.append("\n".join(v))
        else: out.append(v)
    s = "\n\n".join(out).replace("****", "").replace("** **", " ")
    # appendice: la separa
    m = re.search(r"^## Appendice.*$", s, flags=re.M)
    app = ""
    if m:
        app = s[m.start():]; s = s[:m.start()].rstrip() + "\n"
    # la conclusione in grassetto diventa una sezione
    s = re.sub(r"^\*\*(Conclusione[^\n]*?)\*\*$", r"## \1", s, flags=re.M)
    open(os.path.join(outdir, "libro.md"), "w").write(s)
    open(os.path.join(outdir, "appendice.md"), "w").write(app)
    n = len(re.findall(r"^# Capitolo", s, flags=re.M))
    print(os.path.basename(pdf), "->", n, "capitoli,", len(s), "caratteri, appendice:", len(app))

if __name__ == "__main__":
    run(sys.argv[1], sys.argv[2])
