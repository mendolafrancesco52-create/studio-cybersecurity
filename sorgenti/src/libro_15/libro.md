# Capitolo 1: Che cos'è il machine learning

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare con parole semplici che cos'è il machine learning, in cosa differisce da una regola scritta a mano e come prepararti l'ambiente.

## 1.1 L'idea in una frase

Con una **regola** dici tu al computer cosa fare: "se ci sono più di 10 accessi falliti in 10 minuti, avvisami". Con il **machine learning** (ML, apprendimento automatico) gli mostri tanti **esempi** e lui ricava da solo la regola.

Un'analogia: insegnare a un bambino a riconoscere i cani. Non gli elenchi le regole ("quattro zampe, coda, abbaia"): gli mostri cento foto di cani e cento di gatti, e a un certo punto sa distinguerli. Allo stesso modo mostri al modello mille finestre di log "normali" e cento "di attacco".

## 1.2 Due famiglie

- **Apprendimento supervisionato**: gli esempi hanno un'**etichetta** ("normale", "attacco"). Il modello impara a prevedere l'etichetta per esempi nuovi. Si usa per classificare.
- **Apprendimento non supervisionato**: gli esempi **non** hanno etichetta. Il modello cerca da solo ciò che si discosta dal resto. Si usa per trovare anomalie.

In questo libro vedrai entrambe.

## 1.3 Cosa non è

- **Non è magia**: il modello impara solo da ciò che gli mostri. Se negli esempi manca un tipo di attacco, non lo riconoscerà.
- **Non sostituisce le regole**: le regole sono precise sui casi noti; il ML aiuta con i casi sfumati. Insieme funzionano meglio.
- **Non è una scatola da fidarsi ciecamente**: ogni modello sbaglia, e un analista deve poter capire perché.

## 1.4 Il flusso di lavoro

Quasi ogni progetto di ML ha le stesse sette tappe, che seguirai nei capitoli:

1. avere dati con una domanda chiara;
2. trasformare i dati in **feature** (colonne numeriche che descrivono ogni esempio): capitolo 2;
3. dividere in dati di **addestramento** e di **prova**: capitolo 3;

4. addestrare un modello: capitoli 4 e 6;
5. **misurarlo** con le metriche giuste: capitolo 5;
6. scegliere una soglia: capitolo 7;
7. verificarlo davvero, nel tempo: capitolo 9.

## 1.5 Preparare l'ambiente

Riusa l'ambiente del Libro 14. Nel terminale Ubuntu:

```
 cd ~/lab14
 source venv/bin/activate
 mkdir -p ~/lab15
 cd ~/lab15
 pip install scikit-learn
 python -c "import sklearn; print(sklearn.__version__)"
```

**scikit-learn** è la libreria di ML più usata per cominciare. Se hai creato un ambiente nuovo, installa anche `pandas` e `matplotlib`.

Nota sulle versioni: questo libro è stato provato con Python 3.13, pandas 3.0.5 e scikit-learn 1.9.1. Con versioni diverse possono comparire piccole differenze nei numeri (soprattutto nei modelli casuali) o nei messaggi.

## 1.6 Se ti blocchi

- `No module named sklearn`: l'ambiente non è attivo o non hai installato `scikit-learn` (il nome del pacchetto è questo, mentre in Python si importa `sklearn`).

## 1.7 Esercizio pratico

1. Prepara la cartella `lab15` e installa scikit-learn.
2. Scrivi tre esempi di problemi di sicurezza adatti alla **classificazione** (con etichetta) e tre adatti alla **ricerca di anomalie** (senza).
3. Per ciascuno, scrivi **quali dati** ti servirebbero.

## Verifica del capitolo

1. Qual è la differenza tra una regola e un modello di ML?
2. Cos'è un'etichetta?
3. Quando si usa l'apprendimento non supervisionato?
4. Perché il ML non sostituisce le regole?
5. Cos'è una feature?

# Capitolo 2: Dalle righe di log alle feature

## Obiettivo del capitolo

Alla fine di questo capitolo avrai creato il dataset del libro e saprai trasformare un log in una tabella adatta al machine learning.

## 2.1 Perché serve una trasformazione

Un modello non legge il testo di un log: legge **numeri in colonne**. Il lavoro di preparazione si chiama **feature engineering** ed è spesso la parte più importante: un buon modello su feature povere perde contro un modello semplice su feature ben pensate.

## 2.2 Il log di sessanta giorni

Il programma `genera_log.py` crea un log **inventato** di 60 giorni con otto utenti, simile a quello del Libro 14 ma più lungo e con più varietà. Contiene:

- traffico normale;
- **casi innocui ma strani**, che un modello deve imparare a non segnalare: password sbagliata più volte e poi corretta, un backup serale pesante, un utente in trasferta all'estero;
- **attacchi** di vari tipi: tentativi ripetuti di accesso (alcuni forti, altri deboli), trasferimenti di dati enormi o moderati, accessi dall'estero con un account altrui;
- dal giorno 45, una **tecnica nuova** che non compare prima: pochi tentativi falliti da un altro computer interno. Ne riparlerai nel capitolo 9.

Non serve capire ogni riga: leggi i commenti e nota che gli attacchi sono generati con intensità casuale, in modo da sovrapporsi in parte ai casi innocui, come succede nella realtà. Salvalo come `genera_log.py`:

```
 # genera_log.py - log di 60 giorni con attacchi INVENTATI
 import csv
 import random
 from datetime import datetime, timedelta
```

```
 random.seed(7)
```

```
 utenti = ["anna", "bruno", "carla", "dario",
           "elena", "fabio", "giulia", "hugo"]
 ip_utente = {u: "10.0.0.%d" % (10 + i) for i, u in enumerate(utenti)}
 ore_lavoro = [8, 9, 9, 10, 11, 12, 13, 14, 14, 15, 16, 17, 18]
 paesi_est = ["RO", "RU", "CN", "NL", "BR", "VN"]
 inizio = datetime(2026, 3, 2)          # lunedi
 GIORNI = 60
 NUOVO = 45                              # dal giorno 45: periodo "nuovo"
 righe = []   # [tempo, utente, ip, esito, paese, byte, attacco]
```

```
 def evento(t, u, ip, esito, paese, byte, att=0):
     righe.append([t, u, ip, esito, paese, max(200, int(byte)), att])
```

```
 def quando(giorno, ora=None):
     if ora is None:
         ora = random.choice(ore_lavoro)
     return inizio + timedelta(days=giorno, hours=ora,
                               minutes=random.randint(0, 40),
                               seconds=random.randint(0, 59))
```

```
 def ip_ext():
     return "203.0.113.%d" % random.randint(2, 250)
```

```
 # 1) traffico normale (nei weekend molto meno)
 for g in range(GIORNI):
     feriale = (inizio + timedelta(days=g)).weekday() < 5
     for u in utenti:
         n = random.randint(6, 12) if feriale else random.randint(0, 2)
         for _ in range(n):
             ok = random.random() > 0.05
             evento(quando(g), u, ip_utente[u],
                    "ok" if ok else "fallito", "IT",
                    random.gauss(50000, 15000))
```

```
 # 2) casi innocui ma "strani" (etichetta 0)
 for _ in range(30):                       # password sbagliata, poi ok
     g, u = random.randrange(GIORNI), random.choice(utenti)
     t = quando(g)
     for k in range(random.randint(3, 5)):
         evento(t + timedelta(seconds=20 * k), u, ip_utente[u],
                "fallito", "IT", random.gauss(50000, 15000))
     evento(t + timedelta(minutes=2), u, ip_utente[u], "ok", "IT", 50000)
 for _ in range(14):                       # backup serale
     g, u = random.randrange(GIORNI), random.choice(utenti)
     evento(quando(g, random.choice([20, 21, 22])), u, ip_utente[u],
            "ok", "IT", random.uniform(300000, 900000))
 for _ in range(7):                        # trasferta all'estero
     g, u = random.randrange(GIORNI), random.choice(utenti)
     pa = random.choice(["FR", "DE", "ES"])
     ipv = "198.51.100.%d" % random.randint(2, 250)
     for k in range(random.randint(2, 4)):
         evento(quando(g) + timedelta(minutes=10 * k), u, ipv,
                "ok", pa, random.gauss(50000, 15000))
```

```
 # 3) attacchi (etichetta 1), distribuiti su tutto il periodo
 def forza_bruta(g, nmin, nmax, ora=None):
     u, ipv = random.choice(utenti), ip_ext()
     pa = random.choice(paesi_est)
     t = quando(g, ora if ora is not None else
                (random.randint(0, 5) if random.random() < 0.6
                 else random.choice(ore_lavoro)))
     for k in range(random.randint(nmin, nmax)):
         evento(t + timedelta(seconds=12 * k), u, ipv,
                "fallito", pa, random.gauss(500, 100), 1)
     if random.random() < 0.35:
         evento(t + timedelta(minutes=15), u, ipv, "ok", pa, 2500, 1)
```

```
 def esfiltrazione(g, bmin, bmax, notte):
     u = random.choice(utenti)
     ora = random.randint(0, 5) if notte else random.choice(ore_lavoro)
     evento(quando(g, ora), u, ip_utente[u], "ok", "IT",
            random.uniform(bmin, bmax), 1)
```

```
 def furto_account(g):
     u, ipv = random.choice(utenti), ip_ext()
     pa = random.choice(paesi_est)
     t = quando(g, random.randint(0, 23))
     for k in range(random.randint(1, 4)):
         evento(t + timedelta(minutes=7 * k), u, ipv, "ok", pa,
                random.gauss(55000, 15000), 1)
```

```
 for g in range(NUOVO):                  # periodo storico
     if random.random() < 0.8:
         forza_bruta(g, 12, 80)
     if random.random() < 0.35:
         forza_bruta(g, 6, 10)
     if random.random() < 0.5:
         esfiltrazione(g, 1200000, 9000000, random.random() < 0.6)
     if random.random() < 0.25:
         esfiltrazione(g, 400000, 900000, False)
     if random.random() < 0.5:
         furto_account(g)
```

```
 for g in range(NUOVO, GIORNI):          # periodo nuovo: stessi attacchi...
     if random.random() < 0.8:
         forza_bruta(g, 12, 80)
     if random.random() < 0.5:
         esfiltrazione(g, 1200000, 9000000, random.random() < 0.6)
     if random.random() < 0.5:
         furto_account(g)
     if random.random() < 0.9:           # ...e una tecnica nuova (lenta,
         u = random.choice(utenti)       # da un altro PC interno)
         altri = [x for x in utenti if x != u]
         t = quando(g, random.choice(ore_lavoro))
         for k in range(random.randint(2, 3)):
             evento(t + timedelta(minutes=9 * k), u,
                    ip_utente[random.choice(altri)], "fallito", "IT",
                    random.gauss(50000, 15000), 1)
 righe.sort(key=lambda r: r[0])
```

```
 with open("accessi_lungo.csv", "w", newline="") as f1, \
         open("verita_lungo.csv", "w", newline="") as f2:
     w1, w2 = csv.writer(f1), csv.writer(f2)
     w1.writerow(["id", "timestamp", "utente", "ip", "esito",
                  "paese", "byte"])
     w2.writerow(["id", "attacco"])
     for i, r in enumerate(righe, start=1):
         w1.writerow([i, r[0].strftime("%Y-%m-%d %H:%M:%S")] + r[1:6])
         w2.writerow([i, r[6]])
```

```
 print("eventi:", len(righe))
 print("eventi di attacco:", sum(r[6] for r in righe))
```

Eseguilo:

```
 eventi: 6131
 eventi di attacco: 2649
```

Sono stati creati `accessi_lungo.csv` (gli eventi) e `verita_lungo.csv` (per ogni evento, se fa parte di un attacco). Il numero di eventi di attacco è alto perché un tentativo ripetuto genera decine di righe: nel capitolo 3 vedrai che si ragiona per **finestre**, non per singoli eventi.

## 2.3 Le finestre e le feature

Un singolo evento dice poco. Raggruppiamo gli eventi per **utente e ora** (una "finestra") e calcoliamo numeri che la descrivono:

- `n_eventi`: quanti eventi;
- `n_falliti`: quanti accessi falliti;
- `perc_falliti`: la quota di fallimenti;
- `byte_totale` e `byte_max`: dati trasferiti;
- `n_ip`: da quanti indirizzi diversi;
- `n_estero`: quanti eventi da paesi diversi da IT;
- `ora` e `notte`: quando.

L'**etichetta** `attacco` è 1 se nella finestra c'è almeno un evento di attacco, altrimenti 0. Salva `crea_feature.py`:

```
 import pandas as pd
```

```
 log = pd.read_csv("accessi_lungo.csv", parse_dates=["timestamp"])
 ver = pd.read_csv("verita_lungo.csv")
 log = log.merge(ver, on="id")
```

```
 log["fallito"] = (log["esito"] == "fallito").astype(int)
 log["estero"] = (log["paese"] != "IT").astype(int)
 log["fascia"] = log["timestamp"].dt.floor("h")
```

```
 g = log.groupby(["utente", "fascia"])
 f = g.agg(n_eventi=("id", "count"),
           n_falliti=("fallito", "sum"),
           byte_totale=("byte", "sum"),
           byte_max=("byte", "max"),
           n_ip=("ip", "nunique"),
           n_estero=("estero", "sum"),
           attacco=("attacco", "max")).reset_index()
```

```
 f["perc_falliti"] = (f["n_falliti"] / f["n_eventi"]).round(3)
 f["ora"] = f["fascia"].dt.hour
 f["notte"] = (f["ora"] < 6).astype(int)
 f["giorno"] = (f["fascia"] - pd.Timestamp("2026-03-02")).dt.days
```

```
 storico = f[f["giorno"] < 45]
 nuovo = f[f["giorno"] >= 45]
 storico.to_csv("finestre_storico.csv", index=False)
 nuovo.to_csv("finestre_nuovo.csv", index=False)
```

```
 for nome, d in (("storico", storico), ("nuovo", nuovo)):
     print("%-8s finestre: %5d   di attacco: %3d (%.1f%%)"
           % (nome, len(d), d["attacco"].sum(),
              100 * d["attacco"].mean()))
 print()
 cols = ["n_eventi", "n_falliti", "byte_max", "n_ip", "n_estero",
         "ora", "attacco"]
 print(storico[cols].head(3).to_string(index=False))
```

Eseguilo:

```
 storico  finestre:  1793   di attacco: 103 (5.7%)
 nuovo    finestre:   612   di attacco:  36 (5.9%)
```

```
  n_eventi  n_falliti  byte_max  n_ip  n_estero  ora  attacco
         1          0     17319     1         0    8        0
         3          1     74801     1         0    9        0
         2          0     63275     1         0   13        0
```

Hai due file: `finestre_storico.csv` (giorni 0-44) e `finestre_nuovo.csv` (giorni 45-59). Il secondo servirà per il test finale, come "il futuro" che il modello non ha mai visto.

## 2.4 Lo squilibrio

Solo circa il **6%** delle finestre è un attacco. In un SOC reale è molto peggio: gli eventi malevoli sono spesso meno dello 0,1%. Questo **squilibrio** (si dice anche classi sbilanciate) è il motivo per cui nel capitolo 5 scoprirai che l'"accuratezza" è un numero ingannevole.

## 2.5 Se ti blocchi

- `FileNotFoundError`: stai eseguendo i programmi fuori da `~/lab15` oppure non hai ancora generato i file. Esegui prima `genera_log.py`, poi `crea_feature.py`.
- Numeri diversi da quelli del libro: non cambiare `random.seed(7)` e le quantità; con un seme diverso il dataset cambia.

## 2.6 Esercizio pratico

1. Esegui i due programmi e controlla i numeri.
2. Apri `finestre_storico.csv` con `head -5` e spiega a parole una riga.
3. Pensa a **due nuove feature** che potrebbero aiutare (per esempio il numero di indirizzi distinti tra i soli accessi falliti) e scrivi come le calcoleresti con pandas.
4. Spiega perché un tentativo ripetuto da un solo indirizzo genera molti eventi ma una sola finestra.

## Verifica del capitolo

1. Perché un modello ha bisogno di numeri e non di testo?
2. Cos'è il feature engineering?
3. Perché il dataset contiene anche casi "innocui ma strani"?
4. Cos'è una finestra e perché si usa?
5. Cosa significa che le classi sono sbilanciate?

# Capitolo 3: Addestramento e test

## Obiettivo del capitolo

Alla fine di questo capitolo saprai dividere i dati in addestramento e prova, e capire perché un modello "stupido" può avere un'ottima accuratezza.

## 3.1 L'esame a sorpresa

Immagina di studiare con un libro di esercizi e poi di fare l'esame con **gli stessi esercizi**: prenderesti 30 senza aver capito nulla. Per misurare quanto il modello ha davvero imparato, devi provarlo su esempi **che non ha mai visto**.

Per questo si dividono i dati:

- **addestramento** (train): gli esempi da cui impara;
- **prova** (test): gli esempi nascosti, usati solo per misurare.

## 3.2 In pratica

Salva come `split.py`:

```
 import pandas as pd
 from sklearn.model_selection import train_test_split
 from sklearn.metrics import accuracy_score, recall_score
```

```
 df = pd.read_csv("finestre_storico.csv")
 colonne = ["n_eventi", "n_falliti", "perc_falliti", "byte_totale",
            "byte_max", "n_ip", "n_estero", "ora", "notte"]
 X = df[colonne]          # le caratteristiche (feature)
 y = df["attacco"]        # l'etichetta: 1 = attacco, 0 = normale
```

```
 X_tr, X_te, y_tr, y_te = train_test_split(
     X, y, test_size=0.25, stratify=y, random_state=42)
```

```
 print("totale  :", len(X), " attacchi: %.1f%%" % (100 * y.mean()))
 print("train   :", len(X_tr), " attacchi: %.1f%%" % (100 * y_tr.mean()))
 print("test    :", len(X_te), " attacchi: %.1f%%" % (100 * y_te.mean()))
 print()
```

```
 # un "modello" stupido: dice sempre "normale"
 previsione = [0] * len(y_te)
 print("accuratezza del modello stupido:",
       round(accuracy_score(y_te, previsione), 3))
 print("richiamo del modello stupido   :",
       round(recall_score(y_te, previsione), 3))
```

Le parti importanti:

- `X` sono le feature, `y` l'etichetta;

- `test_size=0.25`: un quarto dei dati va nel test;
- `stratify=y`: mantiene la stessa **proporzione di attacchi** nei due gruppi (altrimenti potresti avere quasi nessun attacco nel test);
- `random_state=42`: rende la divisione ripetibile.

Risultato:

```
 totale  : 1793  attacchi: 5.7%
 train   : 1344  attacchi: 5.7%
 test    : 449  attacchi: 5.8%
```

```
 accuratezza del modello stupido: 0.942
 richiamo del modello stupido   : 0.0
```

## 3.3 Il modello stupido

Le ultime righe del programma creano un "modello" che risponde sempre **normale**. Ottiene un'accuratezza del **94,2%**, un numero che sembra ottimo, ma non trova nemmeno un attacco (richiamo 0). Questa è la **trappola dell'accuratezza**: se il 94% dei dati è normale, dire sempre "normale" dà il 94%.

Regola d'oro: ogni modello va confrontato con una **baseline**, cioè con il risultato di una strategia banale. Se il tuo modello non batte la baseline sulle metriche giuste, non serve.

## 3.4 La perdita di informazioni (data leakage)

Un errore classico è lasciare che **informazioni del test finiscano nell'addestramento**. Esempi:

- normalizzare o scegliere le feature usando **tutti** i dati prima della divisione;
- avere una colonna che contiene già la risposta (per esempio un campo "esito dell'indagine");
- mettere nel test eventi quasi identici a quelli dell'addestramento, come due righe consecutive dello stesso attacco.

Il risultato è un modello che sembra bravissimo e poi delude nel mondo reale. Per questo nel capitolo 9 userai anche un test **nel tempo**.

## 3.5 Se ti blocchi

- `ValueError` in `stratify`: ci sono troppo pochi esempi di una classe.
- Se i numeri cambiano a ogni esecuzione, controlla `random_state`.

## 3.6 Esercizio pratico

1. Esegui `split.py` e annota le percentuali.
2. Cambia `test_size` a 0.5 e a 0.1: come cambiano le dimensioni dei gruppi?
3. Togli `stratify=y` e ripeti più volte con `random_state` diversi: la proporzione di attacchi nel test resta stabile?
4. Spiega con parole tue perché l'accuratezza del 94,2% del modello stupido non vale nulla.

## Verifica del capitolo

1. Perché si divide il dataset in addestramento e prova?
2. Cosa fa `stratify`?
3. Cos'è una baseline e a cosa serve?
4. Perché un'accuratezza del 94% può essere inutile?
5. Cos'è il data leakage? Fai un esempio.

# Capitolo 4: Il primo modello, un albero

**decisionale**

## Obiettivo del capitolo

Alla fine di questo capitolo avrai addestrato un albero decisionale, saprai leggerne le regole e interpretare il primo rapporto di valutazione.

## 4.1 Il gioco delle venti domande

Un **albero decisionale** funziona come il gioco "indovina chi": pone una serie di domande sì/no sulle feature ("n_estero è maggiore di 2,5?") e a ogni risposta si avvicina alla decisione. Il suo grande vantaggio per la sicurezza è che **si può leggere**: è un insieme di regole, ricavate dai dati.

## 4.2 In pratica

Salva come `albero.py`:

```
 import pandas as pd
 from sklearn.model_selection import train_test_split
 from sklearn.tree import DecisionTreeClassifier, export_text
 from sklearn.metrics import classification_report
```

```
 df = pd.read_csv("finestre_storico.csv")
 colonne = ["n_eventi", "n_falliti", "perc_falliti", "byte_totale",
            "byte_max", "n_ip", "n_estero", "ora", "notte"]
 X, y = df[colonne], df["attacco"]
 X_tr, X_te, y_tr, y_te = train_test_split(
     X, y, test_size=0.25, stratify=y, random_state=42)
```

```
 albero = DecisionTreeClassifier(max_depth=3, random_state=42)
 albero.fit(X_tr, y_tr)
```

```
 print(export_text(albero, feature_names=colonne))
 previsti = albero.predict(X_te)
 print(classification_report(y_te, previsti,
                             target_names=["normale", "attacco"]))
```

`max_depth=3` limita l'albero a tre livelli di domande: un albero più profondo imparerebbe a memoria anche i dettagli casuali degli esempi (**overfitting**, lo vedrai ancora). `fit` è il comando che **addestra**; `predict` produce le previsioni.

Risultato:

```
 |--- n_estero <= 2.50
 |   |--- byte_max <= 254700.00
 |   |   |--- n_estero <= 0.50
 |   |   |   |--- class: 0
 |   |   |--- n_estero >  0.50
 |   |   |   |--- class: 0
 |   |--- byte_max >  254700.00
 |   |   |--- ora <= 19.00
 |   |   |   |--- class: 1
 |   |   |--- ora >  19.00
 |   |   |   |--- class: 0
 |--- n_estero >  2.50
 |   |--- class: 1
```

```
               precision    recall  f1-score   support
```

```
      normale       0.99      1.00      1.00       423
      attacco       1.00      0.85      0.92        26
```

```
     accuracy                           0.99       449
    macro avg       1.00      0.92      0.96       449
 weighted avg       0.99      0.99      0.99       449
```

## 4.3 Come leggerlo

La parte con le linee verticali mostra le regole imparate. Lette in italiano:

- se gli eventi dall'estero sono **più di 2**, allora è un **attacco**;
- altrimenti, se il trasferimento massimo supera circa 254.000 byte **e** non è sera tarda (ora fino alle 19), allora è un **attacco**;
- in tutti gli altri casi, è **normale**.

Sembrano ragionevoli: i tentativi forti arrivano da indirizzi esterni, i trasferimenti enormi sono insoliti. Nota anche una ramificazione **inutile** (due rami che portano alla stessa risposta): gli alberi a volte ne contengono.

Il rapporto finale (`classification_report`) dice, per la classe attacco: **precisione 1,00** (tutti gli avvisi erano veri) e **richiamo 0,85** (ha trovato 22 attacchi su 26). Ha perso 4 attacchi. Sono finestre con **pochi eventi dall'estero e traffico normale**, cioè furti di account discreti. Le regole dell'albero non possono vederli.

## 4.4 Pregi e difetti

- **Pregi**: leggibile, veloce, non richiede preparazioni particolari.
- **Difetti**: un singolo albero è instabile (piccole modifiche ai dati possono cambiarlo molto) e tende all'overfitting se è profondo.

## 4.5 Se ti blocchi

- `ValueError: could not convert string to float`: una feature contiene testo. I modelli accettano solo numeri.
- L'albero ti sembra troppo semplice? È voluto: con `max_depth=3` conta la leggibilità.

## 4.6 Esercizio pratico

1. Esegui `albero.py` e traduci in italiano le regole dell'albero.
2. Cambia `max_depth` a 1, a 5 e a 10: come cambiano le regole e il rapporto? Dopo quale profondità i risultati smettono di migliorare?
3. Esegui il programma con `random_state=1` e `random_state=2` nel **modello** (non nella divisione): l'albero cambia?
4. Disegna sul quaderno l'albero con `max_depth=3`.

## Verifica del capitolo

1. Perché un albero decisionale è utile per la sicurezza?
2. Cosa fa `fit` e cosa fa `predict`?
3. Cosa significa `max_depth`?
4. Quali attacchi ha perso l'albero e perché?
5. Cos'è l'overfitting?

# Capitolo 5: Misurare davvero

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere una matrice di confusione, calcolare precisione, richiamo e F1, e scegliere il modello in base al costo degli errori.

## 5.1 Le quattro caselle

Quando un modello giudica una finestra, può fare quattro cose:

- **vero positivo (VP)**: attacco, e lo segnala;
- **falso positivo (FP)**: normale, ma lo segnala (falso allarme);
- **falso negativo (FN)**: attacco, ma non lo segnala (attacco perso);
- **vero negativo (VN)**: normale, e non lo segnala.

Le tre misure che userai sempre:

- **precisione** = VP diviso (VP più FP): quando suona l'allarme, quante volte ha ragione;
- **richiamo** = VP diviso (VP più FN): quanti attacchi vengono trovati;
- **F1**: una media che premia l'equilibrio tra le due.

Sono le stesse del Libro 14, ma qui le calcola `scikit-learn` per te.

## 5.2 Un modulo comune

Per non ripetere le stesse righe in ogni programma, crea `comune.py`: contiene l'elenco delle feature e due funzioni per caricare i dati.

```
 # comune.py - funzioni condivise dai programmi del libro
 import pandas as pd
 from sklearn.model_selection import train_test_split
```

```
 COLONNE = ["n_eventi", "n_falliti", "perc_falliti", "byte_totale",
            "byte_max", "n_ip", "n_estero", "ora", "notte"]
```

```
 def carica_storico():
     df = pd.read_csv("finestre_storico.csv")
     X, y = df[COLONNE], df["attacco"]
     return train_test_split(X, y, test_size=0.25, stratify=y,
                             random_state=42)
```

```
 def carica_nuovo():
     df = pd.read_csv("finestre_nuovo.csv")
     return df[COLONNE], df["attacco"]
```

## 5.3 Due modelli a confronto

La **regressione logistica** è un modello semplice che calcola una probabilità. Ha bisogno che le feature abbiano scale simili, per questo si usa `StandardScaler` dentro una **pipeline** (una catena di passi eseguiti in ordine). L'opzione `class_weight="balanced"` dice al modello di dare più peso agli esempi rari, cioè agli attacchi.

Salva come `metriche.py`:

```
 from sklearn.linear_model import LogisticRegression
 from sklearn.pipeline import make_pipeline
 from sklearn.preprocessing import StandardScaler
 from sklearn.metrics import (confusion_matrix, precision_score,
                              recall_score, f1_score)
 from comune import carica_storico
```

```
 X_tr, X_te, y_tr, y_te = carica_storico()
```

```
 modelli = {
     "regressione": make_pipeline(
         StandardScaler(), LogisticRegression(max_iter=1000)),
     "regr. bilanciata": make_pipeline(
         StandardScaler(),
         LogisticRegression(max_iter=1000, class_weight="balanced")),
 }
```

```
 for nome, m in modelli.items():
     m.fit(X_tr, y_tr)
     p = m.predict(X_te)
     tn, fp, fn, tp = confusion_matrix(y_te, p).ravel()
     print(nome)
     print("  VP=%d  FP=%d  FN=%d  VN=%d" % (tp, fp, fn, tn))
     print("  precisione=%.2f  richiamo=%.2f  F1=%.2f"
           % (precision_score(y_te, p), recall_score(y_te, p),
              f1_score(y_te, p)))
```

Risultato:

```
 regressione
   VP=20  FP=0  FN=6  VN=423
   precisione=1.00  richiamo=0.77  F1=0.87
 regr. bilanciata
   VP=24  FP=6  FN=2  VN=417
   precisione=0.80  richiamo=0.92  F1=0.86
```

## 5.4 Come leggerlo

- La **prima** regressione ha precisione 1,00: nessun falso allarme. Ma il richiamo è 0,77 e perde 6 attacchi su 26.
- La **seconda** (bilanciata) trova 24 attacchi su 26 (richiamo 0,92) a prezzo di 6 falsi allarmi (precisione 0,80).

- Le due hanno un F1 simile (0,87 e 0,86), ma **non sono equivalenti**: dipende da cosa costa di più.

Chiediti sempre: **quanto costa un attacco perso e quanto costa un falso allarme?** In un SOC piccolo e sommerso di avvisi, un modello con meno falsi allarmi può essere preferibile. Dove un attacco perso è catastrofico, si accetta più rumore. La scelta non è matematica: è una decisione di lavoro.

## 5.5 Se ti blocchi

- `ConvergenceWarning`: il modello non è riuscito a convergere; aumenta `max_iter` o controlla di aver usato `StandardScaler`.
- Se non ricordi quale lettera è quale, ripeti: **precisione = "quando suona, ho ragione?"**; **richiamo = "li ho presi tutti?"**.

## 5.6 Esercizio pratico

1. Crea `comune.py` ed esegui `metriche.py`.
2. Calcola a mano precisione e richiamo di entrambi i modelli partendo da VP, FP, FN, e verifica che coincidano.
3. Aggiungi `from sklearn.metrics import classification_report` e stampa il rapporto per la regressione bilanciata.
4. Scrivi un paragrafo: in quale tipo di SOC sceglieresti la prima regressione e in quale la seconda?

## Verifica del capitolo

1. Cos'è un falso negativo? Perché è il più pericoloso?
2. Come si calcola la precisione?
3. Come si calcola il richiamo?
4. Cosa fa `class_weight="balanced"`?
5. Perché la scelta tra due modelli non è solo una questione di numeri?

# Capitolo 6: La foresta casuale

## Obiettivo del capitolo

Alla fine di questo capitolo saprai usare una foresta casuale e leggere l'importanza delle feature, con i suoi limiti.

## 6.1 Tanti alberi, una decisione

Un singolo albero è instabile. Una **foresta casuale** (random forest) ne addestra **centinaia**, ognuno su un campione diverso di dati e di feature, e poi li fa **votare**. Come in una giuria: un giurato può sbagliare, la maggioranza sbaglia meno. È uno dei modelli più usati per partire perché funziona bene con poca messa a punto.

## 6.2 In pratica

Salva come `foresta.py`:

```
 import pandas as pd
 from sklearn.ensemble import RandomForestClassifier
 from sklearn.metrics import precision_score, recall_score
 from comune import carica_storico, COLONNE
```

```
 X_tr, X_te, y_tr, y_te = carica_storico()
```

```
 foresta = RandomForestClassifier(n_estimators=200, random_state=42,
                                  class_weight="balanced")
 foresta.fit(X_tr, y_tr)
 p = foresta.predict(X_te)
 print("precisione=%.2f  richiamo=%.2f"
       % (precision_score(y_te, p), recall_score(y_te, p)))
 print()
```

```
 imp = pd.Series(foresta.feature_importances_, index=COLONNE)
 print("importanza delle feature:")
 print(imp.sort_values(ascending=False).round(3))
```

Risultato:

```
 precisione=0.96  richiamo=1.00
```

```
 importanza delle feature:
 n_estero        0.257
 byte_max        0.216
 byte_totale     0.176
 ora             0.105
 n_eventi        0.091
 n_falliti       0.066
 notte           0.054
 perc_falliti    0.027
 n_ip            0.009
 dtype: float64
```

## 6.3 Come leggerlo

La foresta ottiene precisione 0,96 e **richiamo 1,00** sul test: trova tutti gli attacchi con pochi falsi allarmi. È migliore dell'albero singolo.

Attenzione a non esaltarti. Il test contiene solo **26 attacchi**: con numeri così piccoli una differenza di uno o due casi cambia molto le percentuali. Inoltre il dataset è **inventato e piuttosto facile**: su dati reali i risultati sono quasi sempre meno belli.

## 6.4 L'importanza delle feature

La seconda parte dell'output mostra quali colonne hanno contato di più: `n_estero`, `byte_max`, `byte_totale`, `ora`. Ha senso: eventi dall'estero e trasferimenti grandi sono i segnali principali dei nostri attacchi. Le feature con importanza quasi nulla (qui `n_ip`) o sono inutili, o non erano utili in **questi** dati.

Due cautele:

- l'importanza dice **cosa ha usato il modello**, non **cosa causa l'attacco**;
- se due feature sono molto simili (come `byte_totale` e `byte_max`), l'importanza si divide tra loro e può trarre in inganno.

## 6.5 Spiegabilità

Un analista non può dire "l'ha deciso il modello". Deve spiegare **perché** un avviso è scattato. Con un albero singolo leggi le regole; con una foresta ti servono strumenti aggiuntivi (come l'importanza delle feature, o librerie di spiegazione che vedrai più avanti). Se non sai spiegare un avviso, fai fatica a fidarti e a farlo accettare ai colleghi.

## 6.6 Se ti blocchi

- Il programma è lento? Riduci il numero di alberi: scrivi `n_estimators=50`.
- I numeri sono leggermente diversi dai miei? Le foreste usano il caso: con `random_state=42` e le stesse versioni dovresti avere lo stesso risultato, con versioni diverse può variare un poco.

## 6.7 Esercizio pratico

1. Esegui `foresta.py`.
2. Cambia `n_estimators` a 10, 50 e 500: come variano precisione e richiamo? Il tempo?
3. Togli la feature `n_estero` da `COLONNE` e ripeti: che cosa succede all'importanza delle altre feature e al richiamo?
4. Spiega in un paragrafo perché l'importanza delle feature non è una prova di causalità.

## Verifica del capitolo

1. Come funziona una foresta casuale?
2. Perché è di solito migliore di un albero singolo?
3. Cosa indica l'importanza delle feature?
4. Perché un test con 26 attacchi non basta per fidarsi?
5. Perché la spiegabilità conta in un SOC?

# Capitolo 7: La soglia

## Obiettivo del capitolo

Alla fine di questo capitolo saprai ottenere probabilità dal modello e scegliere la soglia che dà il giusto numero di avvisi.

## 7.1 Il modello non dice sì o no

Dietro a `predict` c'è una **probabilità**: il modello stima, per ogni finestra, quanto è probabile un attacco. `predict` usa una soglia di 0,5. Ma **la soglia la scegli tu**, ed è lo strumento principale per regolare il compromesso tra falsi allarmi e attacchi persi.

## 7.2 In pratica

`predict_proba` restituisce le probabilità. Salva come `soglia.py`:

```
 from sklearn.ensemble import RandomForestClassifier
 from sklearn.metrics import precision_score, recall_score
 from comune import carica_storico
```

```
 X_tr, X_te, y_tr, y_te = carica_storico()
 foresta = RandomForestClassifier(n_estimators=200, random_state=42)
 foresta.fit(X_tr, y_tr)
```

```
 prob = foresta.predict_proba(X_te)[:, 1]   # probabilita di "attacco"
```

```
 print("soglia  avvisi  precisione  richiamo")
 for s in (0.1, 0.2, 0.3, 0.5, 0.7, 0.9):
     p = (prob >= s).astype(int)
     prec = precision_score(y_te, p, zero_division=0)
     ric = recall_score(y_te, p)
     print(" %.1f     %4d      %.2f       %.2f"
           % (s, p.sum(), prec, ric))
```

Risultato:

```
 soglia  avvisi  precisione  richiamo
  0.1       31      0.84       1.00
  0.2       30      0.87       1.00
  0.3       29      0.90       1.00
  0.5       24      1.00       0.92
  0.7       24      1.00       0.92
  0.9       20      1.00       0.77
```

## 7.3 Come leggerlo

- A soglia **bassa** (0,1) il modello segnala 31 finestre: trova tutti gli attacchi (richiamo 1,00) ma con più falsi allarmi (precisione 0,84).
- A soglia **media** (0,5) segnala 24 finestre: precisione 1,00, richiamo 0,92: perde due attacchi.
- A soglia **alta** (0,9) segnala solo 20 finestre: nessun falso allarme ma richiamo 0,77.

Non esiste la soglia "giusta": dipende da **quanti avvisi un analista può gestire** e da **quanto è grave perdere un attacco**. Un SOC che riesce a esaminare 30 avvisi al giorno può scegliere una soglia bassa; uno che ne riesce a esaminare 10 sceglierà una soglia più alta, accettando di perdere qualcosa o, meglio, aggiungendo altri controlli.

## 7.4 Pensare in "avvisi al giorno"

Un modo concreto per scegliere: parti dal **numero di avvisi che puoi gestire** e cerca la soglia che li produce. Poi misura quanti attacchi trova. È una conversazione utile con il responsabile del SOC: non "quale F1 vogliamo?", ma "quanti avvisi al giorno e con che richiamo?".

## 7.5 Se ti blocchi

- Se la tabella ha soglie con zero avvisi, la precisione non è definita: per questo c'è `zero_division=0`.
- Se `predict_proba` restituisce due colonne, la seconda (`[:, 1]`) è la probabilità della classe 1, cioè l'attacco.

## 7.6 Esercizio pratico

1. Esegui `soglia.py`.
2. Aggiungi le soglie 0.4 e 0.6 all'elenco. Dove cambia davvero qualcosa?
3. Scrivi un programma che, per soglie da 0.05 a 0.95 a passi di 0.05, trovi **la più alta** che mantiene richiamo 1,00 sul test.
4. Supponi che il SOC possa gestire al massimo 25 avvisi nel test: quale soglia sceglieresti e con quale richiamo?

## Verifica del capitolo

1. Cos'è `predict_proba`?
2. Cosa succede alzando la soglia?
3. Cosa succede abbassandola?
4. Come si sceglie la soglia in un SOC reale?
5. Perché conviene ragionare in "avvisi al giorno"?

# Capitolo 8: Anomalie senza etichette

## Obiettivo del capitolo

Alla fine di questo capitolo saprai usare un algoritmo non supervisionato per cercare finestre anomale e capirne i limiti.

## 8.1 Quando non hai etichette

Nel mondo reale spesso **non hai** esempi etichettati di attacchi: nessuno ti ha detto quali sono. Puoi comunque chiedere al computer di cercare ciò che è **diverso dalla norma**. È una forma di apprendimento non supervisionato.

## 8.2 L'isolation forest

L'**isolation forest** si basa su un'idea elegante: un punto strano è **facile da isolare**. Immagina di tagliare a caso una nuvola di punti con linee: un punto lontano dagli altri rimane solo dopo pochi tagli, uno nel mezzo ne richiede molti. Il modello conta quanti tagli servono e dà un punteggio.

Una parola chiave: **contamination**, cioè la **quota di anomalie che ti aspetti**. È un parametro che tu devi dare.

## 8.3 In pratica

Il modello **non vede** le etichette durante l'addestramento: le usiamo solo dopo, per valutarlo. Salva come `anomalie_ml.py`:

```
 from sklearn.ensemble import IsolationForest
 from sklearn.metrics import precision_score, recall_score
 from comune import carica_storico
```

```
 X_tr, X_te, y_tr, y_te = carica_storico()
```

```
 # non supervisionato: il modello NON vede le etichette
 iso = IsolationForest(n_estimators=200, contamination=0.06,
                       random_state=42)
 iso.fit(X_tr)
```

```
 p = (iso.predict(X_te) == -1).astype(int)    # -1 = anomalia
 print("finestre segnalate:", p.sum(), "su", len(p))
 print("precisione=%.2f  richiamo=%.2f"
       % (precision_score(y_te, p), recall_score(y_te, p)))
```

```
 print()
 print("che succede se sbaglio 'contamination'?")
 for c in (0.01, 0.06, 0.20):
     m = IsolationForest(n_estimators=200, contamination=c,
                         random_state=42).fit(X_tr)
     q = (m.predict(X_te) == -1).astype(int)
     print(" contamination=%.2f  segnalate=%3d  prec=%.2f  ric=%.2f"
           % (c, q.sum(), precision_score(y_te, q, zero_division=0),
              recall_score(y_te, q)))
```

Risultato:

```
 finestre segnalate: 31 su 449
 precisione=0.71  richiamo=0.85
```

```
 che succede se sbaglio 'contamination'?
  contamination=0.01  segnalate=  3  prec=1.00  ric=0.12
  contamination=0.06  segnalate= 31  prec=0.71  ric=0.85
  contamination=0.20  segnalate= 96  prec=0.27  ric=1.00
```

## 8.4 Come leggerlo

- Con `contamination=0.06` (cioè indovinando la quota giusta) il modello segnala 31 finestre, con precisione 0,71 e richiamo 0,85. Non è male per un modello che **non ha mai visto un'etichetta**, ma è peggio della foresta supervisionata.
- Con `contamination=0.01` segnala solo 3 finestre: precisione perfetta ma perde quasi tutto (richiamo 0,12).
- Con `contamination=0.20` segnala 96 finestre: trova tutto ma con precisione 0,27, cioè quasi tre avvisi su quattro sono falsi.

La lezione: nei metodi non supervisionati il parametro più importante è **una scommessa** sulla quota di anomalie. Nella realtà non la conosci; di solito la si tara osservando quanti avvisi un analista riesce a gestire.

## 8.5 Quando si usa

- all'inizio, quando non hai etichette;
- per **scoprire** comportamenti nuovi o strani da far esaminare a un analista (che poi li etichetterà, creando i dati per un modello supervisionato);
- come **seconda opinione** accanto alle regole.

Un'anomalia non è per forza un attacco: un backup pesante o una trasferta sono anomalie innocue. Per questo un modello non supervisionato **segnala da esaminare**, non da bloccare.

## 8.6 Se ti blocchi

- `contamination` accetta valori tra 0 e 0,5 (oppure `"auto"`).
- Se tutti i punteggi ti sembrano uguali, controlla che le feature non siano costanti.

## 8.7 Esercizio pratico

1. Esegui `anomalie_ml.py`.
2. Prova `contamination` a 0.03, 0.10 e 0.15: disegna una tabella con avvisi, precisione e richiamo.
3. Addestra il modello **solo sulle finestre normali** (`X_tr[y_tr == 0]`) e confronta: cambia qualcosa?
4. Scrivi un paragrafo: in quali situazioni preferiresti un modello non supervisionato a uno supervisionato?

## Verifica del capitolo

1. Qual è la differenza tra supervisionato e non supervisionato?
2. Come funziona l'idea dell'isolation forest?
3. Cosa significa `contamination`?
4. Perché un'anomalia non è per forza un attacco?
5. Perché nel SOC un modello non supervisionato segnala "da esaminare"?

# Capitolo 9: Validazione seria e deriva

## Obiettivo del capitolo

Alla fine di questo capitolo saprai usare la validazione incrociata, verificare un modello nel tempo e riconoscere il problema della deriva.

## 9.1 Un solo test non basta

Finora hai valutato i modelli con **una sola divisione** dei dati. Se la divisione ti ha dato un test fortunato, il risultato è ingannevole. La **validazione incrociata** (cross-validation) divide i dati in, per esempio, cinque parti e ripete cinque volte: ogni volta una parte fa da test, le altre quattro da addestramento. Ottieni **cinque misure** invece di una e vedi quanto variano.

## 9.2 Il passato e il futuro

Ma c'è un problema più serio: la validazione incrociata mescola i dati, e così il modello vede il "futuro" durante l'addestramento. In un SOC il modello viene addestrato sul **passato** e deve funzionare sul **futuro**. Il test onesto è quindi **temporale**: addestri sui giorni 0-44 e provi sui giorni 45-59.

Nei dati c'è una trappola costruita apposta: dal giorno 45 compare una **tecnica d'attacco nuova**, che nel passato non c'era (pochi tentativi falliti da un altro computer interno, molto simili a un errore di password).

## 9.3 In pratica

Salva come `validazione.py`:

```
 import pandas as pd
 from sklearn.ensemble import RandomForestClassifier
 from sklearn.model_selection import StratifiedKFold, cross_val_score
 from sklearn.metrics import precision_score, recall_score
 from comune import COLONNE
```

```
 storico = pd.read_csv("finestre_storico.csv")
 nuovo = pd.read_csv("finestre_nuovo.csv")
 X, y = storico[COLONNE], storico["attacco"]
```

```
 foresta = RandomForestClassifier(n_estimators=200, random_state=42,
                                  class_weight="balanced")
```

```
 # 1) validazione incrociata sul passato: 5 prove diverse
 cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
 punti = cross_val_score(foresta, X, y, cv=cv, scoring="recall")
 print("richiamo nelle 5 prove:", punti.round(2))
 print("media %.2f   variazione %.2f" % (punti.mean(), punti.std()))
 print()
 # 2) il test vero: addestro sul passato, provo sul periodo NUOVO
 foresta.fit(X, y)
 Xn, yn = nuovo[COLONNE], nuovo["attacco"]
 p = foresta.predict(Xn)
 print("sul periodo nuovo: precisione=%.2f  richiamo=%.2f"
       % (precision_score(yn, p), recall_score(yn, p)))
```

```
 persi = nuovo[(yn == 1) & (p == 0)]
 print("attacchi persi:", len(persi), "su", int(yn.sum()))
 print(persi[["n_eventi", "n_falliti", "n_ip", "n_estero", "ora"]]
       .head(6).to_string(index=False))
```

```
 # 3) rimedio: riaddestro includendo la prima meta' del periodo nuovo
 prima = nuovo[nuovo["giorno"] < 52]
 seconda = nuovo[nuovo["giorno"] >= 52]
 X2 = pd.concat([X, prima[COLONNE]])
 y2 = pd.concat([y, prima["attacco"]])
 foresta.fit(X2, y2)
 p2 = foresta.predict(seconda[COLONNE])
 print()
 print("dopo il riaddestramento, sull'ultima settimana:")
 print("precisione=%.2f  richiamo=%.2f"
       % (precision_score(seconda["attacco"], p2),
          recall_score(seconda["attacco"], p2)))
```

Risultato:

```
 richiamo nelle 5 prove: [1.   1.   0.95 1.   1.  ]
 media 0.99   variazione 0.02
```

```
 sul periodo nuovo: precisione=0.88  richiamo=0.61
 attacchi persi: 14 su 36
  n_eventi  n_falliti  n_ip  n_estero  ora
         3          3     2         0   14
         2          2     2         0   11
         2          2     2         0   12
         3          3     2         0   14
         2          2     1         0   11
         4          3     4         0   13
```

```
 dopo il riaddestramento, sull'ultima settimana:
 precisione=0.82  richiamo=0.90
```

## 9.4 Come leggerlo

1. **Validazione incrociata**: richiamo 1,00 quasi sempre (0,95 in una prova), media 0,99. Sul passato il modello sembra eccellente.

2. **Periodo nuovo**: il richiamo **crolla a 0,61**. Il modello ha perso 14 attacchi su 36, quasi tutti della tecnica nuova. Guarda le righe perse: poche finestre con 2-3 fallimenti, nessun evento dall'estero. Il modello non ha mai visto una cosa simile e le ha scambiate per errori di password. Questa è la **deriva** (in inglese drift): il mondo cambia, e il modello addestrato sul passato non lo sa.
3. **Rimedio**: riaddestrando con la prima metà del periodo nuovo (con le etichette corrette, perché qualcuno le ha esaminate), il richiamo sulla settimana successiva torna a **0,90**.

Due lezioni importanti:

- **un buon risultato sul passato non garantisce nulla sul futuro**;
- un modello di rilevamento va **monitorato e riaddestrato** con regolarità, e serve un processo in cui gli analisti **etichettano i casi nuovi**.

C'è anche un'altra lezione, più sottile: gli attaccanti **si adattano**. Un modello noto può essere aggirato imitando il comportamento normale. Nel Libro 16 vedrai gli attacchi ai sistemi di ML.

## 9.5 Se ti blocchi

- `ValueError` in `cross_val_score`: controlla che in ogni parte ci siano abbastanza esempi della classe rara (`StratifiedKFold` aiuta).
- Se i risultati del periodo nuovo sono diversi dai miei, controlla di aver generato i dati con il seme originale.

## 9.6 Esercizio pratico

1. Esegui `validazione.py` e commenta ciascuno dei tre blocchi di risultati.
2. Aggiungi una feature, per esempio **il numero di indirizzi diversi tra i soli accessi falliti**, e verifica se aiuta con la tecnica nuova **senza riaddestrare** con dati del periodo nuovo. Se ti serve, modifica `crea_feature.py` e rigenera i file.
3. Cambia lo spazio di tempo: riaddestra con 3 giorni del periodo nuovo invece di 7. Quanti giorni servono per recuperare il richiamo?
4. Scrivi una procedura di 5 passi per un SOC che vuole mantenere aggiornato un modello di rilevamento.

## Verifica del capitolo

1. Cos'è la validazione incrociata e perché è meglio di un solo test?
2. Perché il test nel tempo è più onesto?
3. Cos'è la deriva?
4. Perché il modello ha perso la tecnica nuova?
5. Come si mantiene aggiornato un modello in un SOC?

# Capitolo 10: Progetto finale, regole,

**modello o entrambi?**

## Obiettivo del capitolo

Alla fine di questo capitolo avrai confrontato regole, modello e un approccio ibrido su dati nuovi, e saprai presentare il progetto con i suoi limiti.

## 10.1 L'idea

Metti insieme tutto e rispondi a una domanda concreta: **su dati mai visti, cosa funziona meglio, le regole scritte a mano, il modello o la combinazione?** Confronterai tre strategie sul periodo nuovo:

- **A, regole**: tre condizioni scritte a mano, come nel Libro 14;
- **B, modello**: la foresta addestrata sul passato;
- **C, ibrido**: avviso se scatta una regola **oppure** il modello.

## 10.2 Il programma

Salva come `progetto.py`:

```
 import pandas as pd
 from sklearn.ensemble import RandomForestClassifier
 from sklearn.metrics import precision_score, recall_score
 from comune import COLONNE
```

```
 storico = pd.read_csv("finestre_storico.csv")
 nuovo = pd.read_csv("finestre_nuovo.csv")
 X, y = storico[COLONNE], storico["attacco"]
 Xn, yn = nuovo[COLONNE], nuovo["attacco"]
```

```
 # A) solo regole, scritte a mano (come nel Libro 14)
 regole = ((Xn["n_falliti"] >= 6) | (Xn["byte_max"] > 1000000)
           | (Xn["n_estero"] > 0)).astype(int)
```

```
 # B) solo modello
 modello = RandomForestClassifier(n_estimators=200, random_state=42,
                                  class_weight="balanced")
 modello.fit(X, y)
 ml = modello.predict(Xn)
```

```
 # C) ibrido: avviso se scatta una regola OPPURE il modello
 ibrido = ((regole == 1) | (ml == 1)).astype(int)
```

```
 def riga(nome, p):
     print("%-10s avvisi=%3d  precisione=%.2f  richiamo=%.2f"
           % (nome, p.sum(), precision_score(yn, p, zero_division=0),
              recall_score(yn, p)))
```

```
 print("periodo nuovo: %d finestre, %d attacchi" % (len(yn), yn.sum()))
 riga("regole", regole)
 riga("modello", ml)
 riga("ibrido", ibrido)
```

Risultato:

```
 periodo nuovo: 612 finestre, 36 attacchi
 regole     avvisi= 28  precisione=0.82  richiamo=0.64
 modello    avvisi= 25  precisione=0.88  richiamo=0.61
 ibrido     avvisi= 28  precisione=0.82  richiamo=0.64
```

## 10.3 Come leggerlo

Sul periodo nuovo, con 36 attacchi:

- le **regole** generano 28 avvisi con precisione 0,82 e richiamo 0,64;
- il **modello** genera 25 avvisi con precisione 0,88 e richiamo 0,61;
- l'**ibrido** coincide con le regole: il modello non aggiunge nulla.

Nessuna delle tre trova la tecnica nuova: sono 13 finestre su 36 e né le regole né il modello ne trovano nemmeno una. Questo è il punto centrale: **il modello non è più "intelligente" delle regole su ciò che non ha mai visto**. Un modello vale se hai dati buoni, aggiornati e un processo di revisione. Non è una scorciatoia.

Questo è anche un risultato più utile di uno "perfetto": ti dice dove sta il problema e cosa fare (nuove feature, nuovi esempi etichettati, regole aggiuntive per la tecnica nuova).

## 10.4 I limiti da dichiarare

In un progetto onesto metti per iscritto:

- i dati sono **sintetici**: gli attacchi sono simulati e più semplici di quelli reali;
- gli attacchi sono il **6%** delle finestre: nella realtà sono molto meno, e la precisione sarebbe molto più difficile da ottenere;
- i test hanno **pochi esempi** positivi: i numeri hanno un margine di errore ampio;
- il modello non è stato provato su dati reali di nessuna azienda;
- non ci sono **attaccanti che si adattano**.

Dichiarare i limiti non indebolisce il progetto: lo rende credibile.

## 10.5 Dati pubblici: come proseguire

Quando vorrai provare su dati più realistici, esistono dataset pubblici usati nella ricerca sul rilevamento di intrusioni: per esempio NSL-KDD, UNSW-NB15 e CIC-IDS2017. Non li ho provati qui, quindi:

- **verifica sempre la licenza e i termini d'uso** sul sito ufficiale;
- controlla le **dimensioni**: alcuni pesano molti gigabyte;
- sappi che i più vecchi hanno **difetti noti** e non rappresentano il traffico di oggi;
- applica **gli stessi principi** di questo libro: divisione corretta, baseline, metriche giuste, test nel tempo.

## 10.6 Etica e legge

Un modello che segnala "utenti sospetti" tocca persone vere. Alcune regole di base:

- non usare dati reali di persone senza **autorizzazione** e senza una base legale;
- il monitoraggio dei dipendenti ha **vincoli** in Italia e in Europa (protezione dei dati personali e norme sul lavoro): in un'azienda reale si coinvolgono il responsabile della protezione dei dati e l'ufficio legale. Non sono un avvocato: questo è un promemoria, non un parere;
- un avviso è un **indizio**, non una colpa: nessuna decisione sulle persone va presa solo perché "l'ha detto il modello";
- cerca di capire se il modello **sbaglia di più** su certi gruppi di utenti (per esempio chi lavora di notte per ruolo).

## 10.7 Metti il progetto nel portfolio

Prepara un README con le sezioni che conosci dal Libro 13: problema, dati, cosa ho fatto, risultati, limiti, prossimi passi. I tuoi punti di forza:

- hai confrontato **modello e regole** su dati mai visti;
- hai misurato la **deriva** e proposto un rimedio;
- hai dichiarato **limiti ed etica**.

È un progetto molto più interessante di "ho addestrato un modello e ho ottenuto il 99%".

## 10.8 Se ti blocchi

- `FileNotFoundError`: esegui prima `genera_log.py` e `crea_feature.py`.
- Risultati diversi: controlla le versioni di Python e scikit-learn.

## 10.9 Esercizio pratico

1. Esegui `progetto.py` e confronta con i numeri del libro.
2. Aggiungi una **quarta regola** per la tecnica nuova (per esempio: almeno 2 fallimenti da almeno 2 indirizzi diversi nella stessa finestra) e verifica quanti attacchi in più trova e quanti falsi allarmi crea. Con questa regola, aggiunta alle altre, io ottengo precisione 0,88 e richiamo 0,97: la regola è semplice, ma è nata **guardando gli errori** del modello.
3. Prova un ibrido diverso: avviso solo se **entrambi** (regole e modello) concordano. Come cambiano precisione e richiamo?
4. Scrivi il README del progetto con le sezioni del paragrafo 10.7.
5. Elenca in cinque righe cosa faresti per portare questo progetto da un laboratorio a un SOC vero.

## Verifica del capitolo

1. Perché il confronto va fatto su dati mai visti?
2. Perché nessuna strategia ha trovato la tecnica nuova?
3. Cos'è un approccio ibrido?
4. Quali limiti dichiareresti in un README di questo progetto?
5. Perché un avviso non è una prova di colpa?

## Conclusione

Hai costruito dall'inizio un flusso di ML per la sicurezza: dalle righe di log alle feature, dall'addestramento alla misura onesta, fino alla verifica nel tempo. Soprattutto hai imparato a **diffidare dei risultati troppo belli** e a chiederti sempre: su quali dati, rispetto a quale baseline, e nel futuro?

Nel **Libro 16** cambierai prospettiva: il modello non è più lo strumento di difesa, ma **il bersaglio**. Vedrai come si attaccano e si difendono i sistemi di machine learning e le applicazioni basate su modelli linguistici.
