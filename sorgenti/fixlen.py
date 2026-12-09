"""Applica correzioni di bilanciamento a un banco: FIX = {(cap, indice): (giusta, d1, d2, d3)} (indice 0-based nel capitolo)."""
import importlib, sys, re
def apply(modname):
    m = importlib.import_module(modname); fx = importlib.import_module(modname.replace("quiz_extra_", "fix_")).FIX
    n = 0
    for (ch, i), opts in fx.items():
        l, q = m.EXTRA[ch][i]
        assert len(q) == 4 and len(opts) == 4, (ch, i)
        m.EXTRA[ch][i] = (l, (q[0], list(opts), 0, q[3])); n += 1
    return m, n
