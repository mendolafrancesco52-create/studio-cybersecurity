import sys, pandas as pd
from comune import FEATURES

SCHEMA = {"tentativi": (0, 5000), "falliti": (0, 5000), "ip_distinti": (1, 500),
          "ore_notte": (0, 5000), "paesi": (1, 100)}

def valida(df):
    """Restituisce (righe buone, righe scartate con il motivo)."""
    mancanti = [c for c in FEATURES if c not in df.columns]
    if mancanti:
        raise ValueError(f"Colonne mancanti: {mancanti}")
    df = df.copy()
    df["motivo"] = ""
    for c, (lo, hi) in SCHEMA.items():
        num = pd.to_numeric(df[c], errors="coerce")
        df.loc[num.isna() & (df["motivo"] == ""), "motivo"] = f"{c}: non e' un numero"
        df.loc[((num < lo) | (num > hi)) & (df["motivo"] == ""), "motivo"] = f"{c}: fuori da {lo}-{hi}"
        df[c] = num
    df.loc[(df["falliti"] > df["tentativi"]) & (df["motivo"] == ""), "motivo"] = "falliti > tentativi"
    ok = df[df["motivo"] == ""].drop(columns="motivo")
    scarti = df[df["motivo"] != ""]
    return ok, scarti

if __name__ == "__main__":
    df = pd.read_csv(sys.argv[1])
    ok, scarti = valida(df)
    print(f"Righe valide: {len(ok)}  scartate: {len(scarti)}")
    scarti.to_csv("quarantena.csv", index=False)
