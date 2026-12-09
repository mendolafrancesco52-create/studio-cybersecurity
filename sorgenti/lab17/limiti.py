import pandas as pd
MAX_RIGHE = 10_000
MAX_BYTE = 5_000_000

def leggi_sicuro(percorso):
    import os
    if os.path.getsize(percorso) > MAX_BYTE:
        raise ValueError("File troppo grande: rifiutato")
    df = pd.read_csv(percorso, nrows=MAX_RIGHE + 1)
    if len(df) > MAX_RIGHE:
        raise ValueError(f"Piu' di {MAX_RIGHE} righe: rifiutato")
    return df

if __name__ == "__main__":
    print(len(leggi_sicuro("nuovo.csv")), "righe lette")
