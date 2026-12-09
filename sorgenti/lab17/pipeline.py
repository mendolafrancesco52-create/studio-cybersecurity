"""Progetto finale: dal file grezzo agli alert, con tutti i controlli dei capitoli 2-9."""
import sys, json, pandas as pd
from limiti import leggi_sicuro
from valida import valida
from servi import carica, punteggi
from alert import priorita, evento
from deriva import psi, stato
from comune import FEATURES

def esegui(percorso):
    registro = json.load(open("registro.json"))
    modello, meta = carica(registro["attivo"])           # ch.3 e 9: impronta verificata
    grezzo = leggi_sicuro(percorso)                      # ch.9: limiti di dimensione
    ok, scarti = valida(grezzo)                          # ch.2: schema e quarantena
    ok = ok.copy(); ok["p"] = punteggi(modello, ok)      # ch.4: previsioni
    storico = pd.read_csv("storico.csv")
    deriva = {f: stato(psi(storico[f], ok[f])) for f in FEATURES}   # ch.7
    with open("eventi.jsonl", "w") as f:                 # ch.5: alert per il SIEM
        n = 0
        for i, (_, r) in enumerate(ok.iterrows()):
            if priorita(r["p"]):
                f.write(json.dumps(evento(r, r["p"], meta, i)) + "\n"); n += 1
    riepilogo = {"modello": meta["versione"], "righe": len(grezzo), "scartate": len(scarti),
                 "alert": n, "deriva": [k for k, v in deriva.items() if v == "DERIVA"]}
    print(json.dumps(riepilogo, ensure_ascii=False))
    return riepilogo

if __name__ == "__main__":
    esegui(sys.argv[1])
