import json, hashlib, datetime, joblib, pandas as pd
from sklearn.ensemble import RandomForestClassifier
from comune import FEATURES

df = pd.read_csv("storico.csv")
modello = RandomForestClassifier(n_estimators=100, random_state=0, class_weight="balanced")
modello.fit(df[FEATURES], df["etichetta"])

joblib.dump(modello, "modello_v1.joblib")
impronta = hashlib.sha256(open("modello_v1.joblib", "rb").read()).hexdigest()
meta = {"versione": "v1", "data": datetime.date.today().isoformat(),
        "dati": "storico.csv", "righe": len(df), "feature": FEATURES, "sha256": impronta}
json.dump(meta, open("modello_v1.json", "w"), indent=2)
print("Salvato modello_v1.joblib")
print("Impronta:", impronta[:16], "...")
