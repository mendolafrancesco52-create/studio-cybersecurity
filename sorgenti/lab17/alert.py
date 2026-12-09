import json, datetime, pandas as pd
from servi import carica, punteggi
from valida import valida

SOGLIE = {"alta": 0.90, "media": 0.60}   # sotto 0.60: nessun alert

def priorita(p):
    if p >= SOGLIE["alta"]: return "alta"
    if p >= SOGLIE["media"]: return "media"
    return None

def evento(riga, p, meta, i):
    return {"@timestamp": datetime.datetime.now(datetime.UTC).isoformat(),
            "event": {"kind": "alert", "id": f"ml-{meta['versione']}-{i}"},
            "rule": {"name": "ml_account_anomalo", "version": meta["versione"]},
            "risk_score": round(float(p) * 100),
            "priority": priorita(p),
            "ml": {"features": {k: int(riga[k]) for k in ("tentativi", "falliti", "ip_distinti", "ore_notte", "paesi")}}}

if __name__ == "__main__":
    modello, meta = carica()
    ok, _ = valida(pd.read_csv("nuovo.csv"))
    ok = ok.copy(); ok["p"] = punteggi(modello, ok)
    n = 0
    with open("eventi.jsonl", "w") as f:
        for i, (_, r) in enumerate(ok.iterrows()):
            if priorita(r["p"]):
                f.write(json.dumps(evento(r, r["p"], meta, i)) + "\n"); n += 1
    print(f"Alert scritti in eventi.jsonl: {n} su {len(ok)} finestre")
