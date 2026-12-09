import numpy as np, pandas as pd

FEATURES = ["tentativi", "falliti", "ip_distinti", "ore_notte", "paesi"]

def genera(n=2000, seed=1, deriva=0.0):
    """Dati SINTETICI: una riga = una finestra di un'ora di un account.
    Il 5% sono attacchi; il 4% sono utenti 'rumorosi' normali (password dimenticata)."""
    rng = np.random.default_rng(seed)
    attacco = rng.random(n) < 0.05
    rumoroso = (~attacco) & (rng.random(n) < 0.04)
    tentativi = rng.poisson(6 + deriva * 4, n) + attacco * rng.poisson(12, n) + rumoroso * rng.poisson(12, n)
    falliti = rng.binomial(tentativi, np.where(attacco, 0.55, np.where(rumoroso, 0.5, 0.08)))
    ip = 1 + rng.poisson(0.4, n) + attacco * rng.poisson(2.5, n)
    notte = rng.binomial(tentativi, np.where(attacco, 0.45, 0.12 + deriva * 0.2))
    paesi = 1 + rng.poisson(0.1, n) + attacco * rng.poisson(0.8, n)
    return pd.DataFrame({"tentativi": tentativi, "falliti": falliti, "ip_distinti": ip,
                         "ore_notte": notte, "paesi": paesi, "etichetta": attacco.astype(int)})
