import json, hashlib, joblib, pandas as pd
from comune import FEATURES
from valida import valida

def carica(versione="v1"):
    meta = json.load(open(f"modello_{versione}.json"))
    nome = f"modello_{versione}.joblib"
    if hashlib.sha256(open(nome, "rb").read()).hexdigest() != meta["sha256"]:
        raise RuntimeError("Impronta diversa: il modello e' stato modificato. Non lo carico.")
    return joblib.load(nome), meta

def punteggi(modello, df):
    """Probabilita' (0-1) che ogni finestra sia un attacco."""
    return modello.predict_proba(df[FEATURES])[:, 1]

if __name__ == "__main__":
    modello, meta = carica()
    ok, scarti = valida(pd.read_csv("nuovo.csv"))
    ok = ok.copy()
    ok["punteggio"] = punteggi(modello, ok)
    print(f"Modello {meta['versione']} - finestre valutate: {len(ok)}")
    print(ok.sort_values("punteggio", ascending=False).head(5)[FEATURES + ["punteggio"]].round(2).to_string(index=False))
