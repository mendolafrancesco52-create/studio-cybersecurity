import json, hashlib, datetime, joblib, pandas as pd
from sklearn.ensemble import RandomForestClassifier
from comune import FEATURES

# I dati nuovi hanno l'etichetta perche' gli analisti hanno confermato o scartato gli alert.
df = pd.concat([pd.read_csv("storico.csv"), pd.read_csv("nuovo_derivato.csv")], ignore_index=True)
modello = RandomForestClassifier(n_estimators=100, random_state=0, class_weight="balanced")
modello.fit(df[FEATURES], df["etichetta"])
joblib.dump(modello, "modello_v2.joblib")
meta = {"versione": "v2", "data": datetime.date.today().isoformat(),
        "dati": "storico.csv + nuovo_derivato.csv", "righe": len(df), "feature": FEATURES,
        "sha256": hashlib.sha256(open("modello_v2.joblib", "rb").read()).hexdigest()}
json.dump(meta, open("modello_v2.json", "w"), indent=2)
json.dump({"attivo": "v1", "precedente": None}, open("registro.json", "w"))
print("Creato modello_v2 (ancora NON attivo). Attivo: v1")
