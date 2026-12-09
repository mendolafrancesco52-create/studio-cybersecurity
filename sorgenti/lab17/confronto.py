import pandas as pd
from servi import carica, punteggi
# Banco di prova: dati con etichetta che il modello NON ha visto in addestramento.
from comune import genera
prova = genera(1500, seed=99, deriva=1.0)
for v in ("v1", "v2"):
    m, _ = carica(v); prova["p"] = punteggi(m, prova)
    a = prova[prova["p"] >= 0.7]; veri = int(a["etichetta"].sum())
    print(f"{v}: alert={len(a):3d} precisione={veri/max(len(a),1):.2f} richiamo={veri/int(prova['etichetta'].sum()):.2f}")
