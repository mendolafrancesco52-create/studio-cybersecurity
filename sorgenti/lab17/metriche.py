import pandas as pd
from servi import carica, punteggi
from valida import valida

modello, meta = carica()
ok, _ = valida(pd.read_csv("nuovo.csv"))
ok = ok.copy(); ok["p"] = punteggi(modello, ok)
print(f"{'soglia':>6} {'alert':>6} {'veri':>5} {'falsi':>6} {'precisione':>11} {'richiamo':>9}")
totale_attacchi = int(ok["etichetta"].sum())
for soglia in (0.3, 0.5, 0.7, 0.9):
    alert = ok[ok["p"] >= soglia]
    veri = int(alert["etichetta"].sum()); falsi = len(alert) - veri
    prec = veri / len(alert) if len(alert) else 0
    ric = veri / totale_attacchi if totale_attacchi else 0
    print(f"{soglia:>6} {len(alert):>6} {veri:>5} {falsi:>6} {prec:>11.2f} {ric:>9.2f}")
