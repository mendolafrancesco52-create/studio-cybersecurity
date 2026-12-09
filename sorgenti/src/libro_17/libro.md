# Capitolo 1: Dal notebook al sistema

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare perché un modello funzionante non è ancora un sistema utilizzabile, conoscerai le parti di una pipeline di rilevamento e avrai pronto il laboratorio del libro.

## 1.1 Un modello non è un sistema

Nei Libri 14 e 15 hai addestrato un modello e ne hai misurato i risultati. Funzionava, ma **solo sul tuo computer, solo quando lo lanciavi tu, solo su file che avevi preparato a mano**. Un analista SOC non può lavorare così: ha bisogno che ogni ora arrivino dati nuovi, che qualcuno li controlli, che il modello li valuti e che gli alert compaiano dove già lavora.

Un'analogia: una ricetta riuscita in cucina di casa non è ancora un ristorante. Per il ristorante servono fornitori affidabili, ingredienti controllati, orari, piatti tutti uguali, un modo per sapere quando qualcosa va storto e qualcuno che risponde se il cliente sta male.

Questo libro ti accompagna dal "modello che funziona" al **sistema che funziona ogni giorno**.

## 1.2 Le parti di una pipeline

Una **pipeline** è una catena di passaggi, ognuno con un compito preciso:

1. **Raccolta**: i dati grezzi arrivano (log, eventi, esportazioni).
2. **Validazione**: si controlla che i dati siano fatti come ci si aspetta.
3. **Previsione**: il modello assegna un punteggio a ogni riga.
4. **Alert**: i punteggi alti diventano eventi leggibili dal SIEM.
5. **Revisione**: un analista conferma o scarta ogni alert.
6. **Monitoraggio**: si controlla che tutto continui a funzionare bene nel tempo.
7. **Aggiornamento**: quando serve, si riaddestra il modello con i dati nuovi.

I capitoli 2-8 costruiscono questi passaggi uno per uno; il capitolo 9 li protegge (è la continuazione del Libro 16); il capitolo 10 mette tutto insieme in un progetto finale.

- **Pipeline**: catena di passaggi automatici che trasforma dati grezzi in risultati utilizzabili.
- **Produzione**: l'ambiente in cui il sistema lavora davvero, con dati reali e persone che si fidano dei suoi risultati.
- **Validazione dei dati**: controllo che i dati in ingresso abbiano le colonne, i tipi e i valori attesi.
- **Alert**: segnalazione generata dal sistema quando un evento sembra sospetto e richiede l'attenzione di un analista.
- **Falso positivo**: alert su un evento che in realtà è normale.

## 1.3 Il laboratorio di questo libro

Tutto il libro usa **dati sintetici**, cioè inventati da un programma. Non serve nessun log vero e non tocchi nessun sistema di altri. Ogni riga descrive **un account in una finestra di un'ora**: quanti tentativi di accesso, quanti falliti, da quanti indirizzi IP, quanti di notte, da quanti paesi. Una colonna `etichetta` dice se quella finestra era un attacco (1) o normale (0).

Nei dati ci sono due difficoltà volute, come nella realtà: gli attacchi sono pochi (circa il 5%) e ci sono utenti normali "rumorosi" che sbagliano più volte la password e somigliano a un attacco.

## 1.4 Esercizio pratico: prepara il laboratorio

Riusa l'ambiente Python del Libro 14. Se non lo hai più, il capitolo 1 del Libro 14 spiega come ricrearlo (servono `numpy`, `pandas` e `scikit-learn`).

```
 cd ~/lab14
 source venv/bin/activate
 mkdir -p ~/lab17
 cd ~/lab17
```

Crea il file `comune.py`, con la funzione che genera i dati sintetici e l'elenco delle colonne che il modello usa:

```
# comune.py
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
```

Crea poi `genera_dati.py`, che produce tre file: il passato (`storico.csv`), un periodo normale (`nuovo.csv`) e un periodo in cui le abitudini degli utenti sono cambiate (`nuovo_derivato.csv`, ti servirà nel capitolo 7):

```
# genera_dati.py
from comune import genera
genera(3000, seed=1).to_csv("storico.csv", index=False)
genera(1000, seed=2).to_csv("nuovo.csv", index=False)
genera(1000, seed=3, deriva=1.0).to_csv("nuovo_derivato.csv", index=False)
print("File creati: storico.csv, nuovo.csv, nuovo_derivato.csv")
```

Eseguilo:

```
 python3 genera_dati.py
```

Dovresti vedere il messaggio con i tre nomi dei file. Poi:

1. Apri `storico.csv` con `head storico.csv` e guarda le prime righe.
2. Disegna sul quaderno la pipeline con le sette scatole.
3. Per ogni scatola scrivi **che cosa potrebbe andare storto**.

## 1.5 Se ti blocchi

- Il comando `python3` non trova `pandas`? Hai dimenticato `source venv/bin/activate`: il prompt deve mostrare `(venv)`.
- Non ricordi dove sia il venv? Ricrealo con `python3 -m venv ~/lab14/venv` e reinstalla i pacchetti con `pip install numpy pandas scikit-learn`.
- I numeri dei tuoi risultati sono leggermente diversi dal libro? Con versioni diverse delle librerie può succedere: conta il ragionamento, non la terza cifra decimale.

## Verifica del capitolo

1. Che cosa distingue un modello da un sistema in produzione?

# Capitolo 2: Le pipeline di dati

## Obiettivo del capitolo

Alla fine di questo capitolo saprai controllare i dati in ingresso con uno schema e mettere in quarantena le righe sbagliate, senza fermare tutto il sistema.

## 2.1 Il principio "spazzatura dentro, spazzatura fuori"

Un modello non protesta mai: se gli dai un numero assurdo, ti risponde comunque con sicurezza. Per questo la prima difesa è **controllare i dati prima che arrivino al modello**. Pensa al controllo bagagli: non apre ogni valigia con sospetto, ma ferma ciò che non rispetta le regole.

Nei sistemi reali i dati sbagliati arrivano per motivi banali: una colonna rinominata dopo un aggiornamento del software, un sensore rotto che manda zeri, un file tagliato a metà, un campo vuoto. Più raramente ci sono motivi malevoli: qualcuno che prova a far fallire il sistema o a farlo sbagliare.

## 2.2 Lo schema

Lo **schema** descrive come devono essere i dati: quali colonne, di che tipo, entro quali valori. Per ogni colonna scegli un minimo e un massimo ragionevoli: non servono limiti perfetti, bastano limiti che escludano l'impossibile.

- **Schema**: descrizione di colonne, tipi e intervalli di valori ammessi in un insieme di dati.
- **Quarantena**: area separata dove finiscono le righe scartate, con il motivo, per poterle analizzare senza perderle.
- **Dato mancante**: valore assente in una riga; va gestito esplicitamente, non ignorato.
- **Valore anomalo**: valore lontano da quelli tipici, che può essere un errore di misura o un evento davvero insolito.
- **Fail-safe**: comportamento prudente quando qualcosa non va: il sistema segnala il problema invece di continuare in silenzio.

## 2.3 Scartare, non fermare

Due errori opposti da evitare. Il primo è **accettare tutto**: il modello valuta dati senza senso e produce alert senza senso. Il secondo è **fermare tutto alla prima riga strana**: basta una riga sbagliata su mille per bloccare il sistema. La via giusta: **scarta le righe sbagliate, salvale in quarantena con il motivo, continua con le altre, e avvisa se gli scarti sono troppi**. Se improvvisamente il 30% delle righe viene scartato, non è colpa di quelle righe: è cambiato qualcosa a monte e qualcuno deve guardare.

Se manca una **colonna intera**, invece, non ha senso continuare: il controllo si ferma con un errore chiaro.

## 2.4 Esercizio pratico: il controllo dello schema

Crea `valida.py`:

```
# valida.py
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
```

Provalo sul file normale:

```
 python3 valida.py nuovo.csv
```

Risultato:

```
 Righe valide: 1000  scartate: 0
```

Ora crea un file "sporco" aggiungendo tre righe sbagliate: la prima ha numeri impossibili, la seconda una parola al posto di un numero, la terza più tentativi falliti che tentativi totali:

```
 cp nuovo.csv nuovo_sporco.csv
 printf '9999,9999,1,0,1,0\n5,2,1,0,boh,0\n5,9,1,0,1,0\n' >> nuovo_sporco.csv
 python3 valida.py nuovo_sporco.csv
```

```
 python3 valida.py nuovo_sporco.csv
```

Risultato:

```
 Righe valide: 1000  scartate: 3
```

Apri `quarantena.csv` e leggi la colonna `motivo`:

```
 cat quarantena.csv
```

Risultato:

```
 tentativi,falliti,ip_distinti,ore_notte,paesi,etichetta,motivo
 9999,9999,1,0,1.0,0,tentativi: fuori da 0-5000
 5,2,1,0,,0,paesi: non e' un numero
 5,9,1,0,1.0,0,falliti > tentativi
```

1. Aggiungi una quarta riga sbagliata a tua scelta e verifica che finisca in quarantena.
2. Aggiungi al controllo un avviso se gli scarti superano il 5% delle righe.
3. Rinomina una colonna in una copia del file e osserva l'errore "Colonne mancanti".

## 2.5 Se ti blocchi

- `printf` non scrive una riga? Controlla di aver usato gli apici singoli e che ogni riga finisca con `\n`.
- `quarantena.csv` risulta vuoto? Vuol dire che non ci sono scarti: ricontrolla di aver lanciato `valida.py` sul file **sporco**.
- Nella quarantena la colonna `paesi` appare vuota per la riga con "boh"? È normale: la parola non era un numero e il controllo l'ha convertita in vuoto prima di scartare la riga.

## Verifica del capitolo

1. Perché le righe scartate vanno salvate e non solo cancellate?

# Capitolo 3: Preparare il modello per la produzione

## Obiettivo del capitolo

Alla fine di questo capitolo saprai salvare un modello con la sua scheda d'identità, calcolarne l'impronta e caricarlo solo se non è stato modificato.

## 3.1 Il modello come file

Un modello addestrato è, alla fine, **un file**. Se lo perdi devi riaddestrarlo; se qualcuno lo cambia, il sistema si comporta in modo diverso senza che nessuno se ne accorga. Per questo un modello in produzione si tratta come un programma: ha un **nome**, una **versione**, una **data**, e si sa **da quali dati è stato addestrato**.

La scheda d'identità è un piccolo file accanto al modello (qui in formato JSON): versione, data, nome dei dati, numero di righe, elenco delle feature e **impronta**.

## 3.2 L'impronta del file

Nel Libro 16 hai visto l'**hash**: un'impronta che cambia se il file cambia anche di un solo byte. La scrivi nella scheda quando salvi il modello e la ricalcoli ogni volta che lo carichi: se non coincide, **non carichi il file**. È come il sigillo su una confezione: non dice che il contenuto sia buono, dice che nessuno l'ha aperta dopo di te.

- **Versione del modello**: nome che identifica una specifica copia addestrata (per esempio v1, v2), per sapere sempre quale è attiva.
- **Scheda del modello**: file di accompagnamento con versione, data, dati usati, feature e impronta.
- **Feature**: caratteristica numerica di una riga di dati che il modello usa per decidere, come i tentativi falliti.
- **Hash (impronta)**: codice calcolato dal contenuto di un file; cambia se il file cambia.
- **Riproducibilità**: capacità di rifare l'addestramento e ottenere lo stesso modello, grazie a dati, parametri e seme casuale registrati.

## 3.3 Riproducibilità

Annota sempre **con quali dati e quali parametri** hai addestrato. Fra sei mesi, quando il modello sbaglierà, ti servirà sapere perché. Fissa il **seme casuale** (`random_state`) così, a parità di dati, riottieni lo stesso risultato.

## 3.4 Esercizio pratico: salvare e caricare con impronta

Crea `addestra.py`:

```
# addestra.py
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
```

```
 python3 addestra.py
```

Risultato:

```
 Salvato modello_v1.joblib
 Impronta: edbdccb53b6f1945 ...
```

Guarda la scheda:

```
 cat modello_v1.json
```

Risultato:

```
 {
   "versione": "v1",
   "data": "2026-12-09",
   "dati": "storico.csv",
   "righe": 3000,
   "feature": [
     "tentativi",
     "falliti",
     "ip_distinti",
     "ore_notte",
     "paesi"
   ],
   "sha256": "edbdccb53b6f1945b8844f5b318a4dd0965233094449337e16c454b57fbbca4d"
 }
```

Ora crea `servi.py`, che carica il modello **solo se l'impronta coincide** e calcola i punteggi:

```
# servi.py
import json, hashlib, joblib, pandas as pd
from comune import FEATURES
from valida import valida

def carica(versione="v1"):
    meta = json.load(open(f"modello_{versione}.json"))
    nome = f"modello_{versione}.joblib"
    if hashlib.sha256(open(nome, "rb").read()).hexdigest() != meta["sha256"]:
        raise RuntimeError("Impronta diversa: il modello e' stato modificato. Non lo carico.")
    return joblib.load(nome), meta

def punteggi(modello, df):
    """Probabilita' (0-1) che ogni finestra sia un attacco."""
    return modello.predict_proba(df[FEATURES])[:, 1]

if __name__ == "__main__":
    modello, meta = carica()
    ok, scarti = valida(pd.read_csv("nuovo.csv"))
    ok = ok.copy()
    ok["punteggio"] = punteggi(modello, ok)
    print(f"Modello {meta['versione']} - finestre valutate: {len(ok)}")
    print(ok.sort_values("punteggio", ascending=False).head(5)[FEATURES + ["punteggio"]].round(2).to_string(index=False))
```

```
 python3 servi.py
```

Risultato:

```
 Modello v1 - finestre valutate: 1000
  tentativi  falliti  ip_distinti  ore_notte  paesi  punteggio
         15       12            7          8      1        1.0
         20       10            5          7      2        1.0
         17        8            2         10      2        1.0
         15        5            8         10      1        1.0
         18       13            3          9      1        1.0
```

Le colonne mostrano le cinque finestre con il punteggio più alto: sono quelle che un analista guarderebbe per prime.

1. Cambia `n_estimators` da 100 a 200, ri-addestra e osserva come cambia l'impronta.
2. Apri `modello_v1.json` e cambia a mano una lettera dell'impronta: che cosa succede lanciando `servi.py`?
3. Aggiungi alla scheda il tuo nome come autore.

## 3.5 Se ti blocchi

- `FileNotFoundError` su `storico.csv`? Sei nella cartella sbagliata: `cd ~/lab17`.
- Errore "Impronta diversa" subito dopo aver addestrato? Probabilmente hai ri-addestrato senza aggiornare la scheda: rilancia `addestra.py` per rifare entrambi.
- `ModuleNotFoundError: comune`? Il file `comune.py` deve stare nella stessa cartella di `servi.py`.

## Verifica del capitolo

1. A che cosa serve confrontare l'impronta prima di caricare un modello?

# Capitolo 4: Servire le previsioni

## Obiettivo del capitolo

Alla fine di questo capitolo saprai distinguere elaborazione a lotti e in tempo reale, e scrivere un piccolo programma che valuta dati nuovi con controlli e senza fidarsi dell'input.

## 4.1 Lotti o tempo reale?

Esistono due modi di far lavorare un modello:

- **A lotti (batch)**: ogni ora (o ogni notte) il programma legge tutti i dati nuovi e li valuta insieme. È semplice, robusto, economico.
- **In tempo reale**: ogni evento viene valutato appena arriva. Serve quando la risposta deve essere immediata (per esempio bloccare un accesso), ma è più complesso da gestire e da proteggere.

Per un SOC junior quasi sempre **i lotti bastano**: un alert dopo pochi minuti è comunque utile, e un sistema semplice si rompe meno. Scegli il tempo reale solo se hai un motivo concreto.

- **Elaborazione a lotti**: valutazione periodica di un insieme di dati accumulati, invece di un evento alla volta.
- **Tempo reale**: valutazione di ogni evento nel momento in cui arriva.
- **Latenza**: tempo che passa tra l'arrivo di un dato e il risultato del sistema.
- **Punteggio**: numero tra 0 e 1 che esprime quanto il modello ritiene probabile che una riga sia un attacco.
- **Inferenza**: uso di un modello già addestrato per valutare dati nuovi.

## 4.2 L'input non è fidato

Il programma che valuta i dati riceve file e valori da altri sistemi. Tratta **tutto come input non fidato** (lo hai imparato in Libro 5 e Libro 16): validalo prima, limita la dimensione, non fidarti dei nomi delle colonne. Nel capitolo 2 hai già lo schema; qui lo usi davanti al modello, **sempre**.

## 4.3 Il punteggio non è una decisione

Il modello non dice "attacco / non attacco": dice un numero. Chi decide è **la soglia**, che sceglierai nel capitolo 6. Tienila fuori dal modello, in un posto dove si cambia facilmente, e scrivi nel log quale soglia hai usato.

## 4.4 Esercizio pratico: valutare un lotto

Hai già `servi.py` dal capitolo 3: contiene la funzione `punteggi()` e un esempio d'uso che passa dalla validazione. Verifica che il flusso sia questo:

1. leggi il file, 2. valida con `valida()`, 3. calcola i punteggi, 4. ordina.

Poi:

1. Esegui `python3 servi.py` e conta quante finestre superano 0,5.
2. Prova a valutare `nuovo_sporco.csv`: modifica la riga di lettura e controlla che le righe sbagliate **non arrivino** al modello.
3. Aggiungi una riga di log con data, versione del modello e numero di righe valutate.

## 4.5 Se ti blocchi

- Il punteggio è sempre 0 o 1? Con pochi alberi il modello è molto sicuro: è normale. Più avanti ragioneremo sulle soglie.
- `KeyError` su una colonna? Il file non ha le colonne attese: la validazione deve fermarsi prima, controlla `comune.FEATURES`.
- Lo script è lento? Non dovrebbe: 1000 righe sono istantanee. Controlla di non aver aperto un file enorme per sbaglio.

## Verifica del capitolo

1. Perché per un SOC junior spesso conviene l'elaborazione a lotti?

# Capitolo 5: Integrazione con il SIEM e gli alert

## Obiettivo del capitolo

Alla fine di questo capitolo saprai trasformare i punteggi in eventi JSON leggibili da un SIEM, con una priorità e abbastanza contesto perché un analista capisca il perché dell'alert.

## 5.1 L'alert è un messaggio per una persona

Un punteggio da solo non serve a nessuno. All'analista servono: **che cosa è successo, su quale account, quando, quanto è grave, quale regola o modello l'ha generato e perché**. Un buon alert si legge in dieci secondi e permette di decidere se aprire un'indagine.

Il SIEM (Libro 11) accetta eventi strutturati, di solito in **JSON** con un campo per riga. Meglio usare nomi di campo ordinati e coerenti, simili a quelli già usati dalle altre regole, così l'analista trova l'alert dove si aspetta.

## 5.2 Le priorità

Non tutti gli alert hanno la stessa urgenza. Due soglie semplici bastano:

- punteggio **alto** (da 0,90): priorità alta, da guardare subito;
- punteggio **medio** (da 0,60): priorità media, da guardare entro la giornata;
- sotto 0,60: nessun alert (la riga resta solo nei dati).

Il motivo di tenere pochi livelli: l'analista deve poter decidere che cosa guardare per primo, non studiare una scala di venti gradini.

- **JSON Lines**: file di testo in cui ogni riga è un evento JSON completo, facile da leggere e da inviare a un SIEM.
- **Priorità**: livello di urgenza dell'alert, che decide in che ordine un analista lo guarda.
- **Contesto**: informazioni che accompagnano l'alert, come le feature che hanno pesato, per capire perché è scattato.
- **Spiegabilità**: capacità di dire perché il modello ha dato quel punteggio, a un livello che un analista capisca.
- **Stanchezza da alert**: perdita di attenzione degli analisti quando ricevono troppi alert inutili.

## 5.3 La stanchezza da alert

Se il sistema genera 500 alert al giorno e 480 sono inutili, dopo una settimana nessuno li leggerà più, compresi i 20 veri. Questo è un rischio **di sicurezza**, non solo di comodità: un sistema rumoroso è un sistema ignorato. Il capitolo 6 spiega come misurarlo.

## 5.4 Esercizio pratico: produrre gli alert

Crea `alert.py`:

```
# alert.py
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
```

```
 python3 alert.py
```

Risultato:

```
 Alert scritti in eventi.jsonl: 41 su 1000 finestre
```

Guarda il primo evento:

```
 head -1 eventi.jsonl
```

Risultato:

```
 {"@timestamp": "2026-12-09T01:17:26.398757+00:00", "event": {"kind": "alert", "id": "ml-v1-49"}, "rule": {"name": "ml_account_anomalo", "version": "v1"}, "risk_score": 100, "priority": "alta", "ml": {"features": {"tentativi": 20, "falliti": 12, "ip_distinti": 2, "ore_notte": 10, "paesi": 1}}}
```

Noterai tutti i campi del modello: orario, identificativo, regola e versione, punteggio da 0 a 100, priorità e le cinque caratteristiche che l'hanno fatto scattare.

1. Conta gli alert per priorità: `grep -c '"alta"' eventi.jsonl` e poi `grep -c '"media"' eventi.jsonl`.
2. Alza la soglia alta a 0,95 e osserva come cambia il numero.
3. Aggiungi un campo `motivo` con una frase breve ("molti tentativi falliti di notte") scelta in base alle feature più alte.

## 5.5 Se ti blocchi

- `AttributeError: datetime has no attribute UTC`? Hai una versione di Python precedente alla 3.11: sostituisci con `datetime.timezone.utc`.
- File `eventi.jsonl` vuoto? Nessuna riga ha superato la soglia media: controlla di aver valutato `nuovo.csv` e non un file senza attacchi.
- Un SIEM vero non c'è nel laboratorio: il file `eventi.jsonl` è il formato che invieresti.

## Verifica del capitolo

1. Perché troppi alert inutili sono un problema di sicurezza?

# Capitolo 6: Metriche e falsi positivi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai misurare precisione e richiamo a diverse soglie, capire il compromesso tra alert falsi e attacchi mancati e scegliere una soglia in modo consapevole.

## 6.1 Quattro risposte possibili

Per ogni finestra il modello e la realtà possono essere d'accordo o no. Ci sono quattro casi:

- **Vero positivo**: alert su un vero attacco. Il sistema ha fatto il suo lavoro.
- **Falso positivo**: alert su un evento normale. Costa tempo all'analista.
- **Falso negativo**: attacco senza alert. È il caso più pericoloso: nessuno lo vede.
- **Vero negativo**: nessun alert su un evento normale. Il caso più comune e invisibile.

## 6.2 Precisione e richiamo

- **Precisione**: tra gli alert generati, la frazione che era davvero un attacco. Una precisione di 0,90 significa che 9 alert su 10 sono utili.
- **Richiamo**: tra gli attacchi veri, la frazione che il sistema ha trovato. Un richiamo di 0,95 significa che sfugge un attacco su venti.
- **Soglia**: valore del punteggio sopra il quale si genera un alert.

Un'analogia: la rete del pescatore. Se la maglia è larga prendi pochi pesci ma quasi tutti quelli giusti (precisione alta, richiamo basso). Se è stretta prendi quasi tutti i pesci, ma anche tanti stivali e alghe (richiamo alto, precisione bassa). **Non esiste la rete perfetta**: scegli in base a quanto costa un'alga e quanto costa un pesce perso.

## 6.3 Il compromesso

Abbassare la soglia aumenta il richiamo e **aumenta anche i falsi positivi**; alzarla fa il contrario. La scelta dipende dal contesto: per un'attività critica (account amministrativi) preferisci non perdere nulla; per un controllo di routine su migliaia di utenti preferisci pochi alert affidabili.

Nota: nei dati reali gli attacchi sono rari. Un modello che dicesse sempre "normale" avrebbe il 95% di accuratezza e sarebbe inutile. Per questo si guardano precisione e richiamo, non l'accuratezza.

- **Vero positivo**: alert corretto su un attacco reale.
- **Falso negativo**: attacco reale che il sistema non segnala.
- **Accuratezza**: frazione di tutte le previsioni corrette; ingannevole quando una classe è molto più rara dell'altra.
- **Carico degli analisti**: numero di alert che le persone riescono a esaminare in un turno di lavoro.
- **Ciclo di feedback**: processo in cui gli analisti confermano o scartano gli alert e queste decisioni tornano al sistema come nuove etichette.

## 6.4 Il feedback degli analisti

Ogni alert chiuso da un analista è un'etichetta nuova: "era vero" oppure "era un falso positivo". Registrare queste decisioni è il modo più economico per avere dati etichettati freschi da usare nel capitolo 8. Un sistema che non raccoglie il feedback non può migliorare.

## 6.5 Esercizio pratico: la tabella delle soglie

Crea `metriche.py`:

```
# metriche.py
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
```

```
 python3 metriche.py
```

Risultato:

```
 soglia  alert  veri  falsi  precisione  richiamo
    0.3     47    38      9        0.81      0.97
    0.5     42    38      4        0.90      0.97
    0.7     40    37      3        0.93      0.95
    0.9     35    34      1        0.97      0.87
```

Leggi la tabella dall'alto in basso: man mano che la soglia sale, gli alert diminuiscono, i falsi calano, la precisione cresce e il richiamo scende.

1. Se gli analisti possono guardare al massimo 30 alert al giorno su 1000 finestre, quale soglia sceglieresti? Quanti attacchi perderesti?
2. Aggiungi la soglia 0,95 alla lista e osserva che cosa accade.
3. Scrivi sul quaderno una frase che giustifichi la tua soglia, come se dovessi spiegarla al responsabile del SOC.

## 6.6 Se ti blocchi

- Troppi numeri? Guarda solo due colonne: **alert** (quanto lavoro) e **richiamo** (quanti attacchi trovi).
- Dividi per zero? È già gestito con `if`: succede quando nessuna riga supera la soglia.
- Precisione e richiamo ti sembrano la stessa cosa? Ricorda: la precisione guarda **gli alert** (sono giusti?), il richiamo guarda **gli attacchi** (li ho trovati?).

## Verifica del capitolo

1. Perché in un sistema di rilevamento l'accuratezza da sola può ingannare?

# Capitolo 7: La deriva dei dati

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare che cos'è la deriva, misurarla con un indice semplice e riconoscere quando il modello ha smesso di essere affidabile.

## 7.1 Il mondo cambia

Un modello impara da dati del passato e li applica al presente. Ma il presente cambia: si assumono persone, si cambiano orari, si introduce una nuova applicazione, un attaccante cambia metodo. Quando i dati nuovi non somigliano più a quelli di addestramento, il modello continua a rispondere con sicurezza, ma **sbaglia più spesso**.

Un'analogia: una guida turistica scritta dieci anni fa. Le strade ci sono ancora, ma alcuni negozi sono chiusi e altri nuovi non ci sono: se la segui alla lettera, ogni tanto ti perdi.

## 7.2 Due tipi di cambiamento

- **Deriva dei dati**: cambia la distribuzione delle feature (per esempio gli utenti ora lavorano di sera).
- **Deriva del concetto**: cambia il significato di "attacco" (per esempio gli attaccanti adottano una tecnica nuova).

Il secondo tipo è più difficile da vedere, perché i dati possono sembrare simili e le etichette dicono altro; si scopre confrontando gli alert con le decisioni degli analisti.

- **Deriva dei dati (data drift)**: cambiamento nel tempo della distribuzione dei dati in ingresso rispetto a quelli usati per addestrare.
- **Deriva del concetto**: cambiamento nel rapporto tra i dati e ciò che si vuole prevedere.
- **Distribuzione**: modo in cui i valori di una feature si ripartiscono, per esempio quanti sono bassi e quanti alti.
- **PSI (Population Stability Index)**: indice che confronta due distribuzioni; vicino a zero significa stabili, valori alti significano che sono cambiate.
- **Dati di riferimento**: dati usati per l'addestramento, che si conservano per confrontarli con quelli nuovi.

## 7.3 L'indice PSI

L'idea è semplice: dividi i valori storici in dieci gruppi di uguale grandezza, poi guarda **quanti dati nuovi finiscono in ogni gruppo**. Se la distribuzione è stabile, ogni gruppo contiene circa il 10%. Se qualche gruppo si svuota o si riempie, l'indice sale. Regola pratica, da prendere come guida e non come legge:

- sotto 0,10: stabile;
- da 0,10 a 0,25: attenzione, guarda meglio;
- oltre 0,25: deriva, probabile problema.

## 7.4 Esercizio pratico: misurare la deriva

Crea `deriva.py`:

```
# deriva.py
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
```

Prima su un periodo normale:

```
 python3 deriva.py nuovo.csv
```

Risultato:

```
 tentativi    PSI =  0.01  OK
 falliti      PSI =  0.00  OK
 ip_distinti  PSI =  0.00  OK
 ore_notte    PSI =  0.00  OK
 paesi        PSI =  0.00  OK
```

Poi sul periodo in cui le abitudini sono cambiate:

```
 python3 deriva.py nuovo_derivato.csv
```

Risultato:

```
 tentativi    PSI =  1.36  DERIVA
 falliti      PSI =  0.08  OK
 ip_distinti  PSI =  0.00  OK
 ore_notte    PSI =  1.98  DERIVA
 paesi        PSI =  0.00  OK
```

Nel secondo caso `tentativi` e `ore_notte` risultano in deriva, mentre le altre feature restano stabili: gli utenti ora fanno più tentativi e anche di notte. Ora misura l'effetto sul modello con `prestazioni.py`:

```
# prestazioni.py
import sys, pandas as pd
from servi import carica, punteggi
modello, meta = carica(sys.argv[2] if len(sys.argv) > 2 else "v1")
df = pd.read_csv(sys.argv[1]); df["p"] = punteggi(modello, df)
alert = df[df["p"] >= 0.7]
veri = int(alert["etichetta"].sum())
print(f"{sys.argv[1]}: alert={len(alert)} precisione={veri/max(len(alert),1):.2f} richiamo={veri/max(int(df['etichetta'].sum()),1):.2f}")
```

```
 python3 prestazioni.py nuovo.csv
```

Risultato:

```
 nuovo.csv: alert=40 precisione=0.93 richiamo=0.95
```
```
 python3 prestazioni.py nuovo_derivato.csv
```

Risultato:

```
 nuovo_derivato.csv: alert=72 precisione=0.61 richiamo=0.94
```

Con la deriva il numero di alert sale e **la precisione crolla**: il modello scambia le nuove abitudini normali per attacchi. Questi due file hanno l'etichetta, quindi puoi misurarlo; in produzione, di solito, l'etichetta arriva dopo, dagli analisti, ed è per questo che la deriva si controlla sui dati prima ancora di conoscere gli errori.

1. Quale feature ha il PSI più alto? Che cosa significa in parole tue?
2. Calcola il PSI di `nuovo.csv` contro se stesso: che valore ti aspetti?
3. Che cosa faresti se vedessi `DERIVA` per tre giorni di fila?

## 7.5 Se ti blocchi

- `RuntimeWarning: divide by zero`? Il codice usa `np.clip` per evitarlo; controlla di aver copiato quella riga.
- PSI uguale a zero ovunque? Stai confrontando il file con se stesso.
- I numeri non coincidono con quelli del libro? Con altre versioni di NumPy le cifre decimali possono variare leggermente.

## Verifica del capitolo

1. Perché si controlla la deriva sui dati anche quando non si conoscono ancora gli errori del modello?

# Capitolo 8: Monitoraggio e aggiornamento

## Obiettivo del capitolo

Alla fine di questo capitolo saprai decidere quando riaddestrare un modello, confrontare la versione nuova con quella attiva su dati mai visti, attivarla in modo controllato e tornare indietro se serve.

## 8.1 Che cosa monitorare

Un sistema in produzione si controlla come un'auto con le spie sul cruscotto. Quattro spie bastano:

1. **Stato**: la pipeline è girata? Quanto tempo ha impiegato?
2. **Dati**: quante righe sono state scartate? C'è deriva?
3. **Alert**: quanti per giorno? Sono molti più o molti meno del solito?
4. **Qualità**: precisione e richiamo, quando arrivano le etichette degli analisti.

Un improvviso zero alert è sospetto quanto un picco: può voler dire che l'attacco è finito, oppure che il sistema è rotto.

## 8.2 Quando riaddestrare

Non serve riaddestrare "ogni tanto": serve quando c'è un motivo. Motivi tipici: deriva confermata, precisione scesa sotto un limite scelto in anticipo, tante nuove etichette disponibili, cambio importante nell'ambiente. Scrivi in anticipo la regola ("se la precisione scende sotto 0,80 per una settimana, si riaddestra") per non decidere sotto pressione.

## 8.3 Non sostituire alla cieca

Un modello nuovo non è automaticamente migliore. Prima di sostituire quello attivo:

- confrontalo con quello vecchio su **dati che nessuno dei due ha visto** (banco di prova);
- se possibile, fallo girare in **modalità ombra**: valuta gli stessi dati in parallelo, ma i suoi alert non arrivano agli analisti, si confrontano soltanto;
- conserva la versione precedente, così puoi fare il **rollback**.

- **Riaddestramento**: nuovo addestramento del modello con dati più recenti o più numerosi.
- **Modalità ombra**: funzionamento in parallelo di un modello nuovo che non influenza gli alert, solo per confrontarne i risultati.
- **Rollback**: ritorno alla versione precedente quando quella nuova dà problemi.
- **Registro dei modelli**: file o archivio che dice quale versione è attiva e quale era la precedente.
- **Banco di prova**: insieme di dati etichettati mai usati per l'addestramento, per confrontare le versioni in modo onesto.

## 8.4 Esercizio pratico: v2, confronto, promozione e rollback

Crea `riaddestra.py`. Usa i dati storici e quelli del periodo con le nuove abitudini, che nel laboratorio hanno l'etichetta (gli analisti l'hanno già confermata):

```
# riaddestra.py
import json, hashlib, datetime, joblib, pandas as pd
from sklearn.ensemble import RandomForestClassifier
from comune import FEATURES

# I dati nuovi hanno l'etichetta perche' gli analisti hanno confermato o scartato gli alert.
df = pd.concat([pd.read_csv("storico.csv"), pd.read_csv("nuovo_derivato.csv")], ignore_index=True)
modello = RandomForestClassifier(n_estimators=100, random_state=0, class_weight="balanced")
modello.fit(df[FEATURES], df["etichetta"])
joblib.dump(modello, "modello_v2.joblib")
meta = {"versione": "v2", "data": datetime.date.today().isoformat(),
        "dati": "storico.csv + nuovo_derivato.csv", "righe": len(df), "feature": FEATURES,
        "sha256": hashlib.sha256(open("modello_v2.joblib", "rb").read()).hexdigest()}
json.dump(meta, open("modello_v2.json", "w"), indent=2)
json.dump({"attivo": "v1", "precedente": None}, open("registro.json", "w"))
print("Creato modello_v2 (ancora NON attivo). Attivo: v1")
```

```
 python3 riaddestra.py
```

Risultato:

```
 Creato modello_v2 (ancora NON attivo). Attivo: v1
```

Crea `confronto.py`, che prova v1 e v2 su dati nuovi generati con un seme diverso:

```
# confronto.py
import pandas as pd
from servi import carica, punteggi
# Banco di prova: dati con etichetta che il modello NON ha visto in addestramento.
from comune import genera
prova = genera(1500, seed=99, deriva=1.0)
for v in ("v1", "v2"):
    m, _ = carica(v); prova["p"] = punteggi(m, prova)
    a = prova[prova["p"] >= 0.7]; veri = int(a["etichetta"].sum())
    print(f"{v}: alert={len(a):3d} precisione={veri/max(len(a),1):.2f} richiamo={veri/int(prova['etichetta'].sum()):.2f}")
```

```
 python3 confronto.py
```

Risultato:

```
 v1: alert=103 precisione=0.66 richiamo=0.99
 v2: alert= 72 precisione=0.86 richiamo=0.90
```

La v2 produce meno alert falsi (precisione più alta) e perde qualche attacco in più (richiamo un po' più basso): è un compromesso, non una vittoria netta. Spetta a te e al SOC decidere se va bene. Se decidi di sì, usa `promuovi.py`:

```
# promuovi.py
import json, sys
reg = json.load(open("registro.json"))
def promuovi(v): reg["precedente"], reg["attivo"] = reg["attivo"], v
def rollback():
    if not reg["precedente"]: raise SystemExit("Nessuna versione precedente.")
    reg["attivo"], reg["precedente"] = reg["precedente"], reg["attivo"]
cmd = sys.argv[1]
promuovi(sys.argv[2]) if cmd == "promuovi" else rollback()
json.dump(reg, open("registro.json", "w"))
print("Registro:", reg)
```

```
 python3 promuovi.py promuovi v2
```

Risultato:

```
 Registro: {'attivo': 'v2', 'precedente': 'v1'}
```

Tornare indietro è un solo comando:

```
 python3 promuovi.py rollback
```

Risultato:

```
 Registro: {'attivo': 'v1', 'precedente': 'v2'}
```

1. Lascia la v1 attiva alla fine dell'esercizio e verifica con `cat registro.json`.
2. Scrivi la regola di riaddestramento del tuo SOC in una frase.
3. Perché il banco di prova non deve contenere righe usate per addestrare la v2?

## 8.5 Se ti blocchi

- `FileNotFoundError: registro.json`? Il file viene creato da `riaddestra.py`: eseguilo prima.
- Il rollback dice "Nessuna versione precedente"? Devi aver promosso almeno una volta.
- Le cifre di `confronto.py` non coincidono? Con versioni diverse di scikit-learn possono variare leggermente.

## Verifica del capitolo

1. Perché si confronta il modello nuovo con quello vecchio su dati mai visti?

# Capitolo 9: Sicurezza e privacy del sistema

## Obiettivo del capitolo

Alla fine di questo capitolo saprai applicare al tuo sistema le difese del Libro 16: integrità del modello, limiti sugli input, accessi minimi e protezione dei dati personali nei log.

## 9.1 Il tuo sistema ora è un bersaglio

Nel Libro 16 hai visto le superfici d'attacco di un sistema di ML. Ora che il tuo sistema funziona davvero, vale per lui. Ripassa le quattro superfici e chiediti per ciascuna che cosa hai già fatto:

1. **Dati**: chi può modificare lo storico o i file in ingresso? (capitoli 2 e 7)
2. **File del modello**: chi può sostituirlo? (capitolo 3: impronta)
3. **Modello in uso**: si può aggirare o sovraccaricare? (limiti e soglie)
4. **Applicazione**: che cosa vede e che cosa può fare il programma?

## 9.2 Integrità del modello

L'impronta del capitolo 3 protegge dalla sostituzione del file. Ma se un attaccante può scrivere anche nella scheda, può cambiare entrambi. Per questo la scheda, o almeno la sua impronta, va custodita **in un posto che chi esegue la pipeline non può modificare** (permessi di sola lettura, oppure un registro separato). Ricordati anche che i file `.joblib` possono contenere codice: **non caricare mai un modello di cui non conosci l'origine**.

## 9.3 Limiti sugli input

Un file enorme o un numero di righe fuori misura può bloccare il sistema (consumo di risorse). Prima di leggere il file controlla dimensione e numero di righe e rifiuta ciò che supera il limite.

## 9.4 Privacy nei log

I dati di sicurezza parlano di persone: nomi account, indirizzi IP, orari di lavoro. Il principio della **minimizzazione**: conserva solo ciò che serve, per il tempo che serve, con accesso limitato. Se per i controlli non serve il nome vero, usa un **pseudonimo**: un codice calcolato dal nome con una chiave segreta. Lo stesso account ottiene sempre lo stesso codice (si possono contare i suoi eventi), ma senza la chiave non si risale al nome. Attenzione: i pseudonimi restano dati personali, quindi vanno protetti anche loro.

- **Integrità**: garanzia che un file o un dato non sia stato modificato in modo non autorizzato.
- **Minimizzazione dei dati**: principio di raccogliere e conservare solo i dati strettamente necessari allo scopo.
- **Pseudonimizzazione**: sostituzione di un identificativo con un codice, in modo che senza una chiave non si risalga alla persona.
- **Minimo privilegio**: ogni programma e ogni persona ha solo i permessi che servono al suo compito.
- **Segreto**: chiave o password che non va mai scritta nel codice né nei log.

## 9.5 Esercizio pratico: tre difese

**A. Manomissione del modello.** Lo script simula una modifica del file e poi lo ripristina:

```
# manomissione.py
import shutil
from servi import carica
shutil.copy("modello_v1.joblib", "copia_v1.joblib")
with open("modello_v1.joblib", "ab") as f:
    f.write(b"X")                      # simula una modifica del file
try:
    carica("v1")
except RuntimeError as e:
    print("Bloccato:", e)
shutil.copy("copia_v1.joblib", "modello_v1.joblib")   # ripristino
carica("v1"); print("Dopo il ripristino: modello caricato")
```

```
 python3 manomissione.py
```

Risultato:

```
 Bloccato: Impronta diversa: il modello e' stato modificato. Non lo carico.
 Dopo il ripristino: modello caricato
```

**B. Pseudonimi nei log.** La chiave segreta viene da una variabile d'ambiente, non dal codice (qui c'è un valore d'esempio solo per il laboratorio):

```
# privacy.py
import hmac, hashlib, os
SEGRETO = os.environ.get("SEGRETO_LOG", "solo-per-il-laboratorio").encode()

def pseudonimo(account):
    """Stesso account -> stesso codice; senza il segreto non si risale al nome."""
    return hmac.new(SEGRETO, account.encode(), hashlib.sha256).hexdigest()[:12]

for a in ("mario.rossi", "mario.rossi", "anna.bianchi"):
    print(a, "->", pseudonimo(a))
```

```
 python3 privacy.py
```

Risultato:

```
 mario.rossi -> aad9152fcf4b
 mario.rossi -> aad9152fcf4b
 anna.bianchi -> 5ed24531952f
```

**C. Limiti sugli input.** Il programma rifiuta file troppo grandi o con troppe righe:

```
# limiti.py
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
```

```
 python3 limiti.py
```

Risultato:

```
 1000 righe lette
```

Poi:

1. Esegui `chmod 600 modello_v1.json` e spiega con parole tue che cosa cambia.
2. Prova `SEGRETO_LOG=altra-chiave python3 privacy.py`: i codici cambiano? Perché?
3. Fai la checklist del Libro 16 (appendice) sul tuo sistema: quali righe sono già soddisfatte e quali no?

Ricorda: questo laboratorio lavora solo su dati sintetici e sul tuo computer.

## 9.6 Se ti blocchi

- `chmod` non fa nulla in una cartella di Windows montata in WSL? Lavora dentro la home di Linux (`~/lab17`), non in `/mnt/c`.
- Dopo `manomissione.py` il modello non si carica? Rilancia `python3 addestra.py` per rifarlo da capo.
- Il segreto di prova è nel codice: in un sistema vero non va mai scritto nel codice né nel repository.

## Verifica del capitolo

1. Perché la pseudonimizzazione non elimina del tutto il rischio per la privacy?

# Capitolo 10: Documentazione, responsabilità e progetto finale

## Obiettivo del capitolo

Alla fine di questo capitolo saprai documentare il tuo sistema, spiegare chi è responsabile di cosa e completare un progetto finale guidato che unisce tutti i passaggi del libro.

## 10.1 Se non è scritto, non esiste

Tra sei mesi non ricorderai più perché hai scelto quella soglia, e il collega che subentra non lo saprà mai. Un sistema senza documentazione è un sistema che nessuno osa toccare. Bastano **due pagine**, scritte quando hai ancora tutto in testa.

## 10.2 La scheda del sistema

La scheda del sistema risponde a sei domande:

1. **Scopo**: che cosa fa il sistema e che cosa **non** fa.
2. **Dati**: quali usa, da dove arrivano, quali sono sintetici o reali, come sono protetti.
3. **Modello**: versione, data, dati di addestramento, impronta.
4. **Prestazioni**: precisione e richiamo alla soglia scelta, misurati su quale banco di prova.
5. **Limiti noti**: dove sbaglia di più e che cosa non vede.
6. **Manutenzione**: chi controlla la deriva, quando si riaddestra, come si fa il rollback.

- **Documentazione**: testo che spiega a chi arriva dopo come funziona il sistema e perché è stato fatto così.
- **Scheda del sistema**: breve documento che riassume scopo, dati, modello, prestazioni, limiti e manutenzione.
- **Responsabilità**: l'impegno di una persona precisa a rispondere di una decisione o di un'attività.
- **Supervisione umana**: principio per cui una persona rivede e può correggere le decisioni importanti del sistema.
- **Limite noto**: situazione in cui il sistema è inaffidabile e che è dichiarata in anticipo.

## 10.3 Chi è responsabile

Il modello non è mai responsabile: lo è **chi lo ha scelto, configurato e messo in produzione**. Per questo ogni azione importante ha un nome accanto: chi approva il modello nuovo, chi decide la soglia, chi risponde agli analisti quando c'è un problema. E le **decisioni gravi** (bloccare un account, avviare un provvedimento) non le prende mai il modello da solo: gli alert sono un aiuto per le persone, non un verdetto.

Dichiara inoltre i **limiti**: se il tuo modello conosce solo gli attacchi di tipo "forza bruta" non deve essere venduto come "rilevatore di tutti gli attacchi".

## 10.4 Esercizio pratico: il progetto finale

Metti insieme i pezzi con `pipeline.py`. Ogni riga del codice richiama un capitolo:

```
# pipeline.py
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
```

Ora fai girare la pipeline su tre file. Prima il periodo normale:

```
 python3 pipeline.py nuovo.csv
```

Risultato:

```
 {"modello": "v1", "righe": 1000, "scartate": 0, "alert": 41, "deriva": []}
```

Poi quello con le nuove abitudini: guarda `alert` e `deriva`:

```
 python3 pipeline.py nuovo_derivato.csv
```

Risultato:

```
 {"modello": "v1", "righe": 1000, "scartate": 0, "alert": 91, "deriva": ["tentativi", "ore_notte"]}
```

Poi quello con le tre righe sbagliate: guarda `scartate`:

```
 python3 pipeline.py nuovo_sporco.csv
```

Risultato:

```
 {"modello": "v1", "righe": 1003, "scartate": 3, "alert": 41, "deriva": []}
```

Vedi che il sistema reagisce in modo diverso a ogni situazione: nel primo caso tutto normale, nel secondo segnala la deriva e gli alert salgono, nel terzo scarta le righe sbagliate e va avanti.

Completa il progetto:

1. **Scheda del sistema**: scrivi `scheda_sistema.md` con le sei sezioni del paragrafo 10.2, usando i numeri reali dei tuoi esperimenti.
2. **Regola di manutenzione**: scrivi in tre righe quando si riaddestra e chi decide.
3. **Prova generale**: simula una settimana. Per ogni giorno scegli uno dei tre file, esegui la pipeline e annota riga di riepilogo e decisione ("tutto bene", "indagare", "riaddestrare").
4. **Autocontrollo**: ripassa la checklist dell'appendice e segna che cosa manca.

Obiettivo di fine libro: hai un sistema che prende dati, li controlla, li valuta, produce alert leggibili, si accorge quando il mondo cambia, si aggiorna in modo controllato ed è protetto. Il resto del percorso, nel Libro 18, tira le somme.

## 10.5 Se ti blocchi

- Non sai da dove iniziare la scheda? Copia le sei domande come titoli e rispondi a una per volta, anche con una sola frase.
- La pipeline dà errore su un file? Leggi l'ultima riga del messaggio: dice quasi sempre il file o la colonna che manca.
- Dubbi su cosa è "dato reale"? In questo libro non ce ne sono: tutto è sintetico. Se un giorno userai dati veri, servono autorizzazione, minimizzazione e accessi controllati.

## Verifica del capitolo

1. Chi risponde delle decisioni di un sistema di rilevamento basato sul ML?
