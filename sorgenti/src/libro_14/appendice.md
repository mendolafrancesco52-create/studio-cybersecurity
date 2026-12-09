## Appendice: Scheda dei comandi pandas

- Carica un CSV: `pd.read_csv("file.csv", parse_dates=["timestamp"])`
- Forma e tipi: `df.shape`, `df.info()`, `df.columns`
- Prime e ultime righe: `df.head()`, `df.tail()`
- Filtro: `df[df["esito"] == "fallito"]`
- Negazione: `df[~df["ip"].str.startswith("10.")]`
- Due condizioni: `df[(a) & (b)]` oppure `df[(a) | (b)]`
- Conteggi: `df["utente"].value_counts()`
- Raggruppa: `df.groupby("utente")["byte"].median()`
- Tabella a doppia entrata: `pd.crosstab(df["utente"], df["esito"])`
- Ora di un timestamp: `df["timestamp"].dt.hour`
- Conta per fascia: `serie.resample("h").count()`
- Media, mediana, p95: `.mean()`, `.median()`, `.quantile(0.95)`
- Salva un grafico: `plt.savefig("grafico.png")`

## Appendice: Errori comuni e rimedi

- **ModuleNotFoundError**: l'ambiente virtuale non è attivo. `source venv/bin/activate`.
- **FileNotFoundError**: sei nella cartella sbagliata. `pwd` e `ls`.
- **KeyError**: nome di colonna sbagliato. `df.columns`.
- **IndentationError**: rientro non coerente. Quattro spazi.
- **ValueError ambiguo**: usa `&` e `|` con le parentesi.
- **Risultati diversi dal libro**: stesso seme, stessi dati; controlla la versione di pandas.

## Appendice: Glossario

- **Anomalia**: evento che si discosta dal comportamento tipico; è un indizio, non una prova.
- **Baseline**: comportamento tipico di un utente o di un sistema.
- **CSV**: tabella scritta come testo, con le colonne separate da virgole.
- **DataFrame**: tabella di pandas.
- **Deviazione standard**: misura di quanto i valori sono sparsi attorno alla media.
- **Falso negativo**: anomalia non segnalata.
- **Falso positivo**: allarme su un evento innocuo.
- **IQR**: scarto interquartile, cioè Q3 meno Q1.
- **JSON Lines**: un evento per riga, in formato JSON.
- **MAD**: mediana degli scarti dalla mediana.
- **Mediana**: il valore di mezzo.
- **Percentile**: valore sotto cui sta una certa percentuale dei dati.
- **Precisione**: quota degli avvisi che erano davvero anomalie.
- **Richiamo**: quota delle anomalie che hai trovato.
- **Seed (seme)**: valore che rende ripetibile un generatore casuale.
- **z-score**: distanza dalla media in deviazioni standard.