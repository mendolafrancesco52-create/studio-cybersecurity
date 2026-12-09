#!/usr/bin/env python3
"""Costruisce src/libro_17/libro.md dai modelli libro17_template_*.md: inserisce il codice di lab17/ e le uscite
ottenute eseguendo davvero i comandi in una cartella pulita (serve un venv con numpy, pandas, scikit-learn)."""
import re, os, shutil, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
PY = sys.argv[1] if len(sys.argv) > 1 else "/tmp/v17/bin/python"
work = "/tmp/lab17b"; shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
os.makedirs("/tmp/lab17bin", exist_ok=True)
pass
env = dict(os.environ, PATH="/tmp/lab17bin:" + os.environ["PATH"])
def run(cmd):
    r = subprocess.run(cmd, shell=True, cwd=work, env=env, capture_output=True, text=True)
    if r.returncode: raise SystemExit(f"ERRORE in '{cmd}':\n{r.stdout}{r.stderr}")
    return (r.stdout + r.stderr).rstrip("\n")
def fence(s): return "```\n" + "\n".join(" " + l for l in s.split("\n")) + "\n```"
def sub(m):
    kind, arg = m.group(1), m.group(2).strip()
    if kind == "file":
        shutil.copy(os.path.join(here, "lab17", arg), os.path.join(work, arg))
        return "Crea il file `%s`:\n\n```\n%s\n```" % (arg, open(os.path.join(work, arg)).read().rstrip("\n").replace("\n", "\n")) if False else "```\n# " + arg + "\n" + open(os.path.join(work, arg)).read().rstrip("\n") + "\n```"
    if kind == "do":
        run(arg); return ""
    out = run(arg)
    return fence(arg).replace("```\n", "```\n", 1) + "\n\nRisultato:\n\n" + "```\n" + "\n".join(" " + l for l in out.split("\n")) + "\n```"
text = ""
for t in ("a", "b"): text += open(os.path.join(here, f"libro17_template_{t}.md")).read().rstrip("\n") + "\n\n"
text = re.sub(r"@@(file|do|out) (.*?)@@", sub, text)
text = re.sub(r"\n{3,}", "\n\n", text).strip() + "\n"
d = os.path.join(here, "src", "libro_17"); os.makedirs(d, exist_ok=True)
open(os.path.join(d, "libro.md"), "w").write(text)
print("Scritto", d, len(text), "caratteri;", text.count("# Capitolo"), "capitoli")
