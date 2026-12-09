import sys, numpy as np, pandas as pd
from comune import FEATURES

def psi(vecchio, nuovo, bins=10):
    """Population Stability Index: quanto e' cambiata la distribuzione di una feature."""
    tagli = np.unique(np.quantile(vecchio, np.linspace(0, 1, bins + 1)))
    tagli[0], tagli[-1] = -np.inf, np.inf
    a = np.histogram(vecchio, tagli)[0] / len(vecchio)
    b = np.histogram(nuovo, tagli)[0] / len(nuovo)
    a, b = np.clip(a, 1e-4, None), np.clip(b, 1e-4, None)
    return float(np.sum((b - a) * np.log(b / a)))

def stato(valore):
    return "OK" if valore < 0.10 else ("ATTENZIONE" if valore < 0.25 else "DERIVA")

if __name__ == "__main__":
    vecchio = pd.read_csv("storico.csv")
    nuovo = pd.read_csv(sys.argv[1])
    for f in FEATURES:
        v = psi(vecchio[f], nuovo[f])
        print(f"{f:<12} PSI = {v:5.2f}  {stato(v)}")
