import sys, pandas as pd
from servi import carica, punteggi
modello, meta = carica(sys.argv[2] if len(sys.argv) > 2 else "v1")
df = pd.read_csv(sys.argv[1]); df["p"] = punteggi(modello, df)
alert = df[df["p"] >= 0.7]
veri = int(alert["etichetta"].sum())
print(f"{sys.argv[1]}: alert={len(alert)} precisione={veri/max(len(alert),1):.2f} richiamo={veri/max(int(df['etichetta'].sum()),1):.2f}")
