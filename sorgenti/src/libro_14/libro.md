# Capitolo 1: Perché i dati contano nella

**difesa**

## Obiettivo del capitolo

Alla fine di questo capitolo avrai pronto un ambiente Python con pandas e matplotlib, e saprai perché un analista di sicurezza ha bisogno di saper lavorare con i dati.

## 1.1 Un mare di righe

Un SOC riceve ogni giorno **milioni di righe di log**: accessi, connessioni, file aperti, errori. Nessuno le legge una per una. Immagina di dover trovare tre persone sospette in uno stadio pieno: non le cerchi guardando tutti in faccia, ma contando, filtrando e confrontando (chi entra di notte? chi porta uno zaino enorme? chi prova dieci porte di fila?).

Python, pandas e un po' di statistica sono il tuo **binocolo**: ti fanno vedere dove guardare.

## 1.2 Cosa farai in questo libro

Lavorerai su un unico file di log **inventato** (accessi di otto utenti per una settimana) in cui sono nascoste alcune anomalie. Passo dopo passo imparerai a:

1. leggere e capire i dati (capitoli 2-4);
2. filtrare, contare e raggruppare (capitolo 5);
3. guardare il tempo: quando succedono le cose (capitolo 6);
4. usare la statistica per distinguere il normale dallo strano (capitoli 7-8);
5. disegnare grafici (capitolo 9);
6. costruire un piccolo rilevatore e **misurare quanto è bravo** (capitolo 10).

Questo libro è la base del Libro 15 (machine learning): senza questi strumenti, un modello è una scatola nera.

## 1.3 Preparare l'ambiente

Usa Ubuntu su WSL2 (come nei libri precedenti). Apri il terminale Ubuntu e digita, una riga alla volta:

```
 sudo apt update
 sudo apt install -y python3 python3-venv python3-pip
 mkdir -p ~/lab14
 cd ~/lab14
 python3 -m venv venv
 source venv/bin/activate
 pip install pandas matplotlib
```

Cosa hai fatto: hai creato una cartella `lab14` e un **ambiente virtuale** (`venv`), cioè una scatola privata dove installare librerie senza toccare il resto del sistema. Ubuntu recenti rifiutano `pip` `install` fuori da un ambiente virtuale: per questo si usa.

Quando l'ambiente è attivo, davanti al prompt compare `(venv)`.

Ogni volta che apri un nuovo terminale devi ricordare due comandi:

```
 cd ~/lab14
 source venv/bin/activate
```

Per uscire dall'ambiente: `deactivate`.

## 1.4 Primo test

```
 python -c "import pandas, matplotlib; print(pandas.__version__)"
```

Se vedi un numero di versione (per esempio 3.0.5), tutto funziona.

Nota sulle versioni: questo libro è stato provato con Python 3.13, pandas 3.0.5 e matplotlib 3.11. Con versioni diverse alcuni risultati possono avere differenze **estetiche** (per esempio la parola `object` al posto di `str` nelle tabelle). Se un comando dà errore, controlla la versione di pandas con il comando qui sopra.

## 1.5 Se ti blocchi

- `command not found: python`: su Ubuntu il comando è `python3` fuori dall'ambiente virtuale; dentro l'ambiente funzionano entrambi.
- `externally-managed-environment`: stai facendo `pip install` fuori dall'ambiente. Esegui `source venv/bin/activate` e riprova.
- `No module named pandas`: l'ambiente non è attivo oppure l'installazione non è finita. Riattivalo e ripeti `pip install pandas matplotlib`.

## 1.6 Una regola d'oro

In tutto il libro lavori **solo su dati inventati da te**. Nei dati reali di un'azienda ci sono nomi, indirizzi e abitudini di persone: non si copiano sul proprio computer, non si pubblicano e non si usano senza autorizzazione.

## 1.7 Esercizio pratico

1. Crea la cartella `lab14` e l'ambiente virtuale come nel paragrafo 1.3.
2. Installa pandas e matplotlib e stampa la versione di pandas.
3. Chiudi il terminale, riaprilo e **rientra nell'ambiente** con i due comandi del paragrafo 1.3.
4. Scrivi in un file di testo, con parole tue, perché un analista ha bisogno di lavorare con i dati.

## Verifica del capitolo

1. Perché non si leggono i log riga per riga?
2. Cos'è un ambiente virtuale e perché si usa?
3. Come si capisce che l'ambiente virtuale è attivo?
4. Quali due comandi devi dare quando apri un nuovo terminale?
5. Perché si usano solo dati inventati in questo libro?

# Capitolo 2: Python essenziale per leggere

**dati**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai usare variabili, liste, dizionari, cicli e funzioni, e leggere un file CSV con il solo Python.

## 2.1 Variabili e tipi

Una **variabile** è un'etichetta attaccata a un valore, come il nome su una scatola. I tipi più comuni: testo (`"anna"`), numeri interi (`3`), numeri con la virgola (`2.5`), vero/falso (`True`, `False`).

## 2.2 Liste e dizionari

Una **lista** è un elenco in ordine (come una fila di persone). Un **dizionario** è una rubrica: a ogni **chiave** corrisponde un **valore**. Un evento di log è, di fatto, un dizionario.

## 2.3 Cicli, condizioni, funzioni

Un **ciclo** `for` ripete un'azione per ogni elemento. Una **condizione** `if` fa scegliere. Una **funzione** è una ricetta con un nome che puoi riusare. In Python il **rientro** (quattro spazi) conta: dice che cosa sta dentro il ciclo o la funzione.

Salva questo codice come `basi.py` (puoi usare `nano basi.py`) ed eseguilo con `python3` `basi.py`:

```
 # variabili e tipi
 utente = "anna"
 tentativi = 3
 ok = True
 print(utente, tentativi, ok)
```

```
 # lista: tanti valori in ordine
 byte = [38796, 52691, 67453, 55281]
 print("quanti:", len(byte), " somma:", sum(byte))
 print("il primo:", byte[0], " l'ultimo:", byte[-1])
```

```
 # dizionario: coppie chiave -> valore
 evento = {"utente": "anna", "ip": "10.0.0.10", "esito": "ok"}
 print(evento["ip"])
 evento["paese"] = "IT"
 print(evento)
```

```
 # ciclo e condizione
 for b in byte:
     if b > 60000:
         print("grande:", b)
```

```
 # funzione
 def media(valori):
     return sum(valori) / len(valori)
```

```
 print("media:", round(media(byte)))
```

Risultato:

```
 anna 3 True
 quanti: 4  somma: 214221
 il primo: 38796  l'ultimo: 55281
 10.0.0.10
 {'utente': 'anna', 'ip': '10.0.0.10', 'esito': 'ok', 'paese': 'IT'}
 grande: 67453
 media: 53555
```

Leggi il programma riga per riga e prevedi il risultato **prima** di guardare l'output: è il modo migliore per imparare.

## 2.4 Leggere un CSV con il solo Python

Un file **CSV** è una tabella scritta come testo, con le colonne separate da virgole. Il modulo `csv` lo legge senza bisogno di librerie esterne. Il file di dati lo creerai nel capitolo 3: per ora leggi il programma, lo eseguirai lì.

```
 import csv
```

```
 falliti = 0
 totale = 0
 per_utente = {}
```

```
 with open("accessi.csv", newline="") as f:
     for riga in csv.DictReader(f):
         totale += 1
         if riga["esito"] == "fallito":
             falliti += 1
             u = riga["utente"]
             per_utente[u] = per_utente.get(u, 0) + 1
```

```
 print("righe:", totale, " falliti:", falliti)
 for u, n in sorted(per_utente.items(), key=lambda x: -x[1]):
     print(u, n)
```

`csv.DictReader` trasforma ogni riga in un dizionario; il programma conta righe e fallimenti, e li somma per utente. Funziona, ma è **lungo**: con pandas (capitolo 4) bastano due righe.

## 2.5 Se ti blocchi

- `IndentationError`: il rientro è sbagliato. Usa sempre quattro spazi, mai un mix di spazi e tabulazioni.
- `NameError`: hai scritto male il nome di una variabile o l'hai usata prima di crearla.
- `SyntaxError`: manca una virgoletta, una parentesi o i due punti dopo `for`, `if` o `def`.
- Leggi sempre **l'ultima riga** del messaggio d'errore e il numero di riga: ti dicono dove guardare.

## 2.6 Esercizio pratico

1. Esegui `basi.py` e verifica che il risultato coincida con quello che avevi previsto.
2. Modifica `basi.py`: aggiungi alla lista un quinto valore e stampa di nuovo somma e media.
3. Crea un dizionario `evento` con le chiavi utente, ip, esito e prova a stampare solo l'esito.
4. Scrivi una funzione `e_grande(valore)` che restituisce `True` se il valore supera 60000, e usala in un ciclo sulla lista.

## Verifica del capitolo

1. Qual è la differenza tra una lista e un dizionario?
2. A cosa serve il rientro in Python?
3. Cosa fa un ciclo `for`?
4. Perché è utile avere funzioni con un nome?

5. Da dove si comincia a leggere un messaggio d'errore?

# Capitolo 3: I dati di laboratorio

## Obiettivo del capitolo

Alla fine di questo capitolo avrai creato il tuo file di log inventato e saprai cosa contiene ogni colonna.

## 3.1 Il dataset

Il programma `genera_dati.py` crea due file:

- `accessi.csv`: i log, con le colonne `id`, `timestamp` (data e ora), `utente`, `ip`, `esito` (`ok` o `fallito`), `paese` e `byte` (quanti dati sono stati trasferiti);
- `verita.csv`: l'elenco degli `id` degli eventi **davvero anomali**, cioè la soluzione.

Nel file `accessi.csv` ci sono alcune anomalie nascoste. **Non ti dico quali.** Nei prossimi capitoli le troverai con i dati, come farebbe un analista. Non aprire `verita.csv` finché non arrivi al capitolo 10: serve per misurare il tuo rilevatore, come la soluzione di un compito.

Gli indirizzi `203.0.113.x` appartengono a un blocco **riservato alla documentazione**: non appartengono a nessuno e sono perfetti per esempi inventati. Gli indirizzi `10.0.0.x` sono interni, di rete privata.

## 3.2 Il programma

Salvalo come `genera_dati.py`. Non serve capire ogni riga adesso: leggi i commenti e nota l'idea, cioè **traffico normale** più alcuni eventi anomali aggiunti a mano.

```
 # genera_dati.py - crea dati di laboratorio INVENTATI
 import csv
 import random
 from datetime import datetime, timedelta
```

```
 random.seed(42)   # stesso seme = stessi dati per tutti
```

```
 utenti = ["anna", "bruno", "carla", "dario",
           "elena", "fabio", "giulia", "hugo"]
 ip_utente = {u: "10.0.0.%d" % (10 + i) for i, u in enumerate(utenti)}
 ore_lavoro = [8, 9, 9, 10, 11, 12, 13, 14, 14, 15, 16, 17, 18]
 inizio = datetime(2026, 3, 2)   # lunedi
```

```
 righe = []   # ogni riga: [tempo, utente, ip, esito, paese, byte, vero]
```

```
 # 1) traffico normale: 7 giorni, 8 utenti
 for giorno in range(7):
     for u in utenti:
         for _ in range(random.randint(6, 12)):
             t = inizio + timedelta(
                 days=giorno,
                 hours=random.choice(ore_lavoro),
                 minutes=random.randint(0, 59),
                 seconds=random.randint(0, 59))
             esito = "ok" if random.random() > 0.05 else "fallito"
             byte = max(1000, int(random.gauss(50000, 15000)))
             righe.append([t, u, ip_utente[u], esito, "IT", byte, 0])
```

```
 # 2) anomalia A: tentativi ripetuti contro bruno (giorno 3, notte)
 t0 = inizio + timedelta(days=3, hours=2, minutes=10)
 for k in range(60):
     t = t0 + timedelta(seconds=15 * k)
     righe.append([t, "bruno", "203.0.113.50", "fallito", "RO", 400, 1])
 t = t0 + timedelta(seconds=15 * 60 + 5)
 righe.append([t, "bruno", "203.0.113.50", "ok", "RO", 2500, 1])
```

```
 # 3) anomalia B: trasferimento enorme di dario (giorno 5, notte)
 t = inizio + timedelta(days=5, hours=3, minutes=12)
 righe.append([t, "dario", ip_utente["dario"], "ok", "IT", 5000000, 1])
```

```
 # 4) anomalia C: accesso di elena dall'estero (giorno 5, notte)
 t = inizio + timedelta(days=5, hours=3, minutes=40)
 righe.append([t, "elena", "203.0.113.77", "ok", "BR", 61000, 1])
```

```
 righe.sort(key=lambda r: r[0])
```

```
 with open("accessi.csv", "w", newline="") as f1, \
         open("verita.csv", "w", newline="") as f2:
     w1 = csv.writer(f1)
     w2 = csv.writer(f2)
     w1.writerow(["id", "timestamp", "utente", "ip", "esito",
                  "paese", "byte"])
     w2.writerow(["id"])
     for i, r in enumerate(righe, start=1):
         w1.writerow([i, r[0].strftime("%Y-%m-%d %H:%M:%S")] + r[1:6])
         if r[6] == 1:
             w2.writerow([i])
```

```
 print("righe scritte:", len(righe))
 print("righe anomale (verita):", sum(r[6] for r in righe))
```

Un dettaglio importante: `random.seed(42)` fissa il generatore casuale. Con lo stesso seme ottieni **gli stessi dati** di questo libro, e quindi gli stessi risultati.

## 3.3 Eseguilo

```
 python3 genera_dati.py
```

Risultato:

```
 righe scritte: 558
 righe anomale (verita): 63
```

Controlla con `head -5 accessi.csv` (mostra le prime cinque righe) e con `wc -l` `accessi.csv` (conta le righe: dovresti vedere 559, cioè 558 eventi più l'intestazione).

Ora puoi anche eseguire `senza_pandas.py` del capitolo 2:

```
 righe: 558  falliti: 79
 bruno 61
 hugo 4
 dario 4
 anna 3
 giulia 3
 elena 2
 carla 1
 fabio 1
```

Un indizio già: un utente ha moltissimi accessi falliti. Tienilo a mente.

## 3.4 Perché serve una "verità"

Nel mondo reale nessuno ti dice quali eventi sono malevoli: è proprio il tuo lavoro scoprirlo. In un laboratorio invece **tu** sai la soluzione, e questo ti permette di misurare quanto è buono un rilevatore: quante anomalie ha trovato e quanti falsi allarmi ha prodotto. È esattamente quello che farai nel capitolo 10, e che si fa nei test di qualità dei sistemi di rilevamento.

## 3.5 Se ti blocchi

- `FileNotFoundError`: stai eseguendo il programma in una cartella diversa da quella dove si trova il file. Usa `pwd` per vedere dove sei e `ls` per vedere i file.
- I numeri sono diversi dai miei: controlla di aver copiato `random.seed(42)` e le altre righe senza modifiche.

## 3.6 Esercizio pratico

1. Crea `genera_dati.py` e generane i file.
2. Apri `accessi.csv` con `head -20 accessi.csv` e descrivi a parole cosa significa ogni colonna.
3. Con `grep fallito accessi.csv | wc -l` conta le righe con un accesso fallito (dovrebbero essere 79).
4. Con `cut -d, -f3 accessi.csv | sort | uniq -c` conta gli eventi per utente: gli utenti hanno numeri simili?

## Verifica del capitolo

1. Cosa contiene la colonna `esito`?
2. A cosa serve `random.seed(42)`?
3. Perché esistono gli indirizzi `203.0.113.x` e perché si usano negli esempi?
4. A cosa serve il file `verita.csv` e perché non va aperto subito?
5. Perché nel mondo reale non esiste un file come `verita.csv`?

# Capitolo 4: pandas, il foglio di calcolo con i

**superpoteri**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai caricare un file di log con pandas, leggerne la struttura e importare anche dati in formato JSON.

## 4.1 Cos'è pandas

**pandas** è una libreria per lavorare con tabelle. La tabella si chiama **DataFrame**: righe e colonne, come un foglio Excel, ma con comandi che puoi scrivere, ripetere e condividere. Una colonna è una **Series**.

L'abitudine è importarlo con un nome corto:

```
 import pandas as pd
```

## 4.2 Caricare i dati

Salva come `carica.py`:

```
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv", parse_dates=["timestamp"])
```

```
 print(df.head())
 print()
 print("righe e colonne:", df.shape)
 print()
 df.info()
```

L'opzione `parse_dates` dice a pandas che la colonna `timestamp` contiene date e orari, non testo: servirà nel capitolo 6.

Risultato:

```
    id           timestamp  utente         ip esito paese   byte
 0   1 2026-03-02 08:15:56   dario  10.0.0.13    ok    IT  38796
 1   2 2026-03-02 08:24:16   fabio  10.0.0.15    ok    IT  52691
 2   3 2026-03-02 08:35:12    anna  10.0.0.10    ok    IT  67453
 3   4 2026-03-02 08:37:30  giulia  10.0.0.16    ok    IT  55281
 4   5 2026-03-02 08:37:35   elena  10.0.0.14    ok    IT  51070
```

```
 righe e colonne: (558, 7)
```

```
 <class 'pandas.DataFrame'>
 RangeIndex: 558 entries, 0 to 557
 Data columns (total 7 columns):
  #   Column     Non-Null Count  Dtype
 ---  ------     --------------  -----
  0   id         558 non-null    int64
  1   timestamp  558 non-null    datetime64[us]
  2   utente     558 non-null    str
  3   ip         558 non-null    str
  4   esito      558 non-null    str
  5   paese      558 non-null    str
  6   byte       558 non-null    int64
 dtypes: datetime64[us](1), int64(2), str(4)
 memory usage: 30.6 KB
```

Come leggerlo:

- `head()` mostra le prime cinque righe;
- `shape` è la forma: 558 righe, 7 colonne;
- `info()` elenca le colonne, quante righe sono piene (`non-null`) e il tipo di ciascuna. `datetime64` significa che le date sono state riconosciute. Con altre versioni di pandas puoi vedere `object` al posto di `str`, e `ns` al posto di `us`: non è un errore.

## 4.3 Le tre domande da farsi sempre

Davanti a un dataset nuovo chiediti:

1. **Quante righe e colonne ci sono?** (`shape`)
2. **Di che tipo sono le colonne?** (`info()`)
3. **Mancano valori?** (`non-null` uguale al numero di righe: qui non manca nulla)

Un analista che salta questo passo rischia di ragionare su dati incompleti.

## 4.4 Dati in formato JSON

Molti sistemi non producono CSV ma **JSON Lines**: un evento per riga, scritto come dizionario. Provalo con `json_righe.py`:

```
 import json
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv").head(3)
```

```
 # scrivo 3 eventi in formato JSON Lines (una riga = un evento)
 with open("mini.jsonl", "w") as f:
     for riga in df.to_dict(orient="records"):
         f.write(json.dumps(riga) + "\n")
```

```
 print(open("mini.jsonl").read())
```

```
 # 1) con il modulo json
 with open("mini.jsonl") as f:
     eventi = [json.loads(r) for r in f]
 print(eventi[0]["utente"], eventi[0]["byte"])
```

```
 # 2) con pandas
 d2 = pd.read_json("mini.jsonl", lines=True)
 print(d2[["utente", "esito", "byte"]])
```

Il programma scrive tre eventi in `mini.jsonl` e li rilegge in due modi: con il modulo `json` e con pandas. Alla fine ottieni una tabella come questa:

```
   utente esito   byte
 0  dario    ok  38796
 1  fabio    ok  52691
 2   anna    ok  67453
```

Il vantaggio di pandas è che trasforma entrambi i formati nello stesso oggetto, il DataFrame.

## 4.5 Se ti blocchi

- `ModuleNotFoundError: No module named 'pandas'`: attiva l'ambiente virtuale.
- `FileNotFoundError`: sei in una cartella diversa da `lab14`.
- `KeyError: 'esito'`: hai scritto male il nome di una colonna. I nomi distinguono tra maiuscole e minuscole: controlla con `df.columns`.

## 4.6 Esercizio pratico

1. Esegui `carica.py` e rispondi: quante righe? quante colonne? c'è qualche valore mancante?
2. Aggiungi `print(df.columns)` e `print(df.dtypes)` e confronta con l'output di `info()`.
3. Aggiungi `print(df.tail(3))` per vedere le ultime tre righe: che orario hanno?

4. Esegui `json_righe.py` e apri `mini.jsonl` con `cat mini.jsonl`.

## Verifica del capitolo

1. Cos'è un DataFrame?
2. Cosa fa `parse_dates`?
3. Cosa ti dice `info()`?
4. Cos'è il formato JSON Lines?
5. Quali sono le tre domande da farsi su un dataset nuovo?

# Capitolo 5: Filtrare, contare, raggruppare

## Obiettivo del capitolo

Alla fine di questo capitolo saprai estrarre da una tabella solo le righe che ti interessano e contare per utente o per indirizzo IP.

## 5.1 Il filtro

Un filtro è una domanda a cui ogni riga risponde sì o no. In pandas si scrive così:

```
 falliti = df[df["esito"] == "fallito"]
```

Si legge: "dammi le righe di `df` dove la colonna `esito` è uguale a `fallito`". Per ottenere il contrario si usa il simbolo `~` (non). Con `.str.startswith("10.")` controlli come inizia un testo.

## 5.2 Contare

`value_counts()` conta quante volte compare ogni valore, dal più frequente: perfetto per trovare chi è fuori dalla norma.

Salva come `filtri.py`:

```
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv", parse_dates=["timestamp"])
```

```
 falliti = df[df["esito"] == "fallito"]
 print("accessi falliti:", len(falliti))
 print()
 print("falliti per utente:")
 print(falliti["utente"].value_counts())
 print()
 print("falliti per IP (primi 3):")
 print(falliti["ip"].value_counts().head(3))
 print()
 esterni = df[~df["ip"].str.startswith("10.")]
 print("accessi da IP non interni:", len(esterni))
 print(esterni[["id", "timestamp", "utente", "ip", "esito", "paese"]]
       .head(5))
```

Risultato:

```
 accessi falliti: 79
```

```
 falliti per utente:
 utente
 bruno     61
 hugo       4
 dario      4
 anna       3
 giulia     3
 elena      2
 carla      1
 fabio      1
 Name: count, dtype: int64
```

```
 falliti per IP (primi 3):
 ip
 203.0.113.50    60
 10.0.0.17        4
 10.0.0.13        4
 Name: count, dtype: int64
```

```
 accessi da IP non interni: 62
       id           timestamp utente            ip    esito paese
 224  225 2026-03-05 02:10:00  bruno  203.0.113.50  fallito    RO
 225  226 2026-03-05 02:10:15  bruno  203.0.113.50  fallito    RO
 226  227 2026-03-05 02:10:30  bruno  203.0.113.50  fallito    RO
 227  228 2026-03-05 02:10:45  bruno  203.0.113.50  fallito    RO
 228  229 2026-03-05 02:11:00  bruno  203.0.113.50  fallito    RO
```

Che cosa vedi? Un utente ha **61 accessi falliti** contro 1-4 di tutti gli altri, e un solo indirizzo ne ha 60, ed è un indirizzo **non interno** che compare a ripetizione. Hai appena fatto il tuo primo rilevamento a occhio: **molti tentativi falliti dallo stesso indirizzo esterno**.

## 5.3 Raggruppare

`groupby` è come dividere i log in mucchietti (uno per utente) e fare un conteggio o una media per ciascuno. `pd.crosstab` costruisce una tabella a doppia entrata.

Salva come `gruppi.py`:

```
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv", parse_dates=["timestamp"])
```

```
 riassunto = df.groupby("utente")["byte"].agg(["count", "median", "max"])
 print(riassunto)
 print()
 tabella = pd.crosstab(df["utente"], df["esito"])
 print(tabella)
```

Risultato:

```
         count   median      max
 utente
 anna       65  50475.0    95535
 bruno     110    400.0    83080
 carla      62  48766.0    72817
 dario      71  51222.0  5000000
 elena      68  51499.5    76567
 fabio      58  51399.5    88919
 giulia     59  49410.0    93131
 hugo       65  47954.0    90764
```

```
 esito   fallito  ok
 utente
 anna          3  62
 bruno        61  49
 carla         1  61
 dario         4  67
 elena         2  66
 fabio         1  57
 giulia        3  56
 hugo          4  61
```

Guarda la colonna `median` (mediana, la scopri nel capitolo 7): per un utente è **400**, contro valori vicini a 50.000 per gli altri. I tentativi di accesso falliti di questo attacco trasferiscono pochissimi dati (circa 400 byte ciascuno), e questo utente ne ha molti. Un'altra conferma dello stesso fenomeno, vista da un'angolazione diversa.

C'è anche un utente il cui massimo è **5.000.000**, cento volte più degli altri. Prendi nota: lo riprenderai nel capitolo 8.

## 5.4 Se ti blocchi

- `ValueError: The truth value of a Series is ambiguous`: hai usato `and` o `or` al posto di `&` e `|`, oppure ti mancano le parentesi attorno alle condizioni. Si scrive `df[(a) &` `(b)]`.
- `AttributeError: Can only use .str accessor`: la colonna non è testo.
- Una tabella vuota non è un errore: significa che il filtro non ha trovato nulla.

## 5.5 Esercizio pratico

1. Esegui `filtri.py` e `gruppi.py`.
2. Estrai gli accessi **riusciti** (`ok`) dell'indirizzo esterno che ha fatto i tentativi: quanti sono? A che ora?
3. Conta gli eventi con `paese` diverso da `IT`: `df[df["paese"] != "IT"]`.
4. Scrivi in due righe cosa sospetti che sia successo all'utente con 61 fallimenti.

## Verifica del capitolo

1. Come si scrive un filtro in pandas?
2. Cosa fa `value_counts()`?
3. Cosa fa `groupby`?
4. Perché un indirizzo esterno con molti fallimenti è un segnale d'allarme?
5. Perché si usano `&` e `|` e non `and` e `or`?

# Capitolo 6: Il tempo racconta la storia

## Obiettivo del capitolo

Alla fine di questo capitolo saprai raggruppare gli eventi per ora e riconoscere quelli fuori dal normale orario di lavoro.

## 6.1 Perché il tempo è decisivo

Un accesso alle 10 del mattino è normale; lo stesso accesso alle 3 di notte, in un ufficio vuoto, merita attenzione. Nei log il **quando** conta quanto il **chi**.

## 6.2 Contare per ora

`resample("h")` divide il tempo in fasce di un'ora e conta gli eventi in ciascuna. Richiede che la colonna del tempo sia l'indice della tabella (`set_index`). Per le fasce da dieci minuti si scrive `"10min"`.

Salva come `tempo.py`:

```
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv", parse_dates=["timestamp"])
 df = df.set_index("timestamp")
```

```
 per_ora = df["id"].resample("h").count()
 print("ore con almeno un evento:", (per_ora > 0).sum())
 print()
 print("le 5 ore con piu eventi:")
 print(per_ora.sort_values(ascending=False).head(5))
 print()
 df["ora"] = df.index.hour
 print("eventi per ora del giorno:")
 print(df["ora"].value_counts().sort_index().head(8))
```

Risultato:

```
 ore con almeno un evento: 79
```

```
 le 5 ore con piu eventi:
 timestamp
 2026-03-05 02:00:00    61
 2026-03-04 14:00:00    17
 2026-03-08 14:00:00    16
 2026-03-06 09:00:00    16
 2026-03-02 09:00:00    15
 Name: id, dtype: int64
```

```
 eventi per ora del giorno:
 ora
 2     61
 3      2
 8     45
 9     69
 10    25
 11    36
 12    36
 13    38
 Name: count, dtype: int64
```

Una fascia oraria ha **61 eventi**, quando le altre ne hanno circa 15. È la notte del 5 marzo, alle 2: la stessa dei tentativi falliti. Nell'ultimo blocco vedi che nelle ore 2 e 3 ci sono eventi mentre l'attività normale comincia alle 8.

Nota sull'indice: nelle versioni di pandas precedenti alla 2.2 la fascia oraria si scrive `"H"` maiuscola.

## 6.3 Cercare gli eventi di notte

`dt.hour` estrae l'ora da una colonna di date. Salva come `notte.py`:

```
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv", parse_dates=["timestamp"])
```

```
 ora = df["timestamp"].dt.hour
 notte = df[ora < 6]
```

```
 print("eventi tra mezzanotte e le 6:", len(notte))
 print()
 print(notte["utente"].value_counts())
 print()
 altri = notte[notte["ip"] != "203.0.113.50"]
 print(altri[["id", "timestamp", "utente", "paese", "byte"]])
```

Risultato:

```
 eventi tra mezzanotte e le 6: 63
```

```
 utente
 bruno    61
 dario     1
 elena     1
 Name: count, dtype: int64
```

```
       id           timestamp utente paese     byte
 422  423 2026-03-07 03:12:00  dario    IT  5000000
 423  424 2026-03-07 03:40:00  elena    BR    61000
```

Ora hai trovato **altri due eventi** fuori orario: un trasferimento da 5 milioni di byte e un accesso riuscito dall'estero, di un utente che di solito lavora dall'Italia. Insieme ai tentativi falliti fanno **tre storie sospette**:

1. molti accessi falliti da un indirizzo esterno, seguiti da un accesso riuscito alle prime ore;
2. un trasferimento di dati enorme, di notte;
3. un accesso riuscito da un paese insolito, di notte.

Un analista le chiamerebbe rispettivamente un tentativo di forzatura di una password, una possibile fuga di dati e un possibile uso illecito di un account. Per ora sono **ipotesi**: servono altri dati per confermarle.

## 6.4 Se ti blocchi

- `TypeError: Only valid with DatetimeIndex`: hai dimenticato `parse_dates` oppure `set_index("timestamp")`.
- La tabella delle ore ha righe a zero: normale, sono ore senza eventi.
- `Invalid frequency`: nella tua versione di pandas la frequenza oraria potrebbe chiamarsi `"H"`.

## 6.5 Esercizio pratico

1. Esegui `tempo.py` e `notte.py`.
2. Cambia `"h"` in `"10min"` in `tempo.py` e guarda come cambiano i picchi.
3. Conta quanti eventi ci sono per giorno della settimana con `df.index.dayofweek` e commenta: c'è attività nel fine settimana?
4. Scrivi per ciascuna delle tre storie una frase che spieghi **perché è sospetta** e quale altra informazione ti servirebbe per capirne di più.

## Verifica del capitolo

1. A cosa serve `resample`?
2. Cosa estrae `dt.hour`?
3. Perché un evento di notte può essere più sospetto?
4. Quali tre storie sospette hai trovato?
5. Perché si parla di ipotesi e non di conferme?

# Capitolo 7: Statistica descrittiva, senza

**paura**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai calcolare media, mediana, deviazione standard e percentili, e capire quando la media inganna.

## 7.1 La storia del bar

In un bar ci sono nove persone che guadagnano 1.500 euro al mese. Entra un miliardario. La **media** degli stipendi nel bar schizza a milioni, ma nessuno nel bar è diventato più ricco, tranne uno. La **mediana**, cioè il valore centrale quando metti tutti in fila, resta 1.500.

Nei log succede lo stesso: un trasferimento enorme sposta la media, non la mediana.

## 7.2 Gli strumenti

- **Media**: somma diviso numero di valori. Sensibile ai valori estremi.
- **Mediana**: il valore di mezzo. Robusta.
- **Deviazione standard**: quanto i valori si allontanano in genere dalla media. Pensa a un tiro al bersaglio: se le frecce sono vicine tra loro, la dispersione è piccola.
- **Percentile**: il 95º percentile (p95) è il valore sotto cui sta il 95% dei dati. Molto usato per stabilire soglie: "oltre il p99 è insolito".

## 7.3 In pratica

Salva come `statistica.py`:

```
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv", parse_dates=["timestamp"])
 b = df["byte"]
```

```
 print("media    :", round(b.mean()))
 print("mediana  :", round(b.median()))
 print("dev.std. :", round(b.std()))
 print("minimo   :", b.min())
 print("massimo  :", b.max())
 print("p95      :", round(b.quantile(0.95)))
 print("p99      :", round(b.quantile(0.99)))
 print()
 senza = b[b < 1000000]
 print("media senza il valore enorme  :", round(senza.mean()))
 print("mediana senza il valore enorme:", round(senza.median()))
```

Risultato:

```
 media    : 53529
 mediana  : 47684
 dev.std. : 210803
 minimo   : 400
 massimo  : 5000000
 p95      : 72845
 p99      : 84728
```

```
 media senza il valore enorme  : 44649
 mediana senza il valore enorme: 47638
```

Come leggerlo:

- la deviazione standard (circa 210.000) è **enorme** rispetto alla media: un segnale che c'è almeno un valore estremo;
- la media (circa 53.500) è più alta della mediana (circa 47.700), tirata verso l'alto dal valore da 5 milioni;
- tolto quel valore, la media scende a circa 44.600, mentre la mediana **cambia pochissimo** (da 47.684 a 47.638);
- il p99 è circa 84.700: il 99% degli eventi sta sotto questa soglia, ma il valore enorme è decine di volte più grande.

La media, da sola, ti avrebbe ingannato. La mediana ti racconta com'è la vita normale.

## 7.4 Quale usare

- Per descrivere "il normale": **mediana** e percentili.
- Per misurare la dispersione: deviazione standard (attento ai valori estremi) o scarto interquartile (capitolo 8).
- Per decidere una soglia: percentili alti o un metodo robusto.

## 7.5 Se ti blocchi

- Se `quantile(0.95)` ti sembra un'astrazione, immagina di mettere in fila 100 eventi dal più piccolo al più grande: il 95º della fila è il p95.
- Se la deviazione standard ti confonde, ignora la formula: ti serve solo l'idea di "quanto sono sparsi i valori".

## 7.6 Esercizio pratico

1. Esegui `statistica.py` e controlla che i numeri coincidano con quelli del libro.
2. Calcola media e mediana dei `byte` **solo per gli accessi falliti** (`df[df["esito"] ==` `"fallito"]`) e **solo per quelli riusciti**. Cosa noti?

3. Calcola il p99 dei byte degli accessi riusciti. Quanti eventi lo superano?
4. Con parole tue: perché per descrivere un "giorno normale" è meglio la mediana della media?

## Verifica del capitolo

1. Perché un solo valore enorme sposta la media?
2. Cos'è la mediana?
3. Cosa misura la deviazione standard?
4. Cosa significa che un valore è sopra il p99?
5. Quale tra media e mediana è più robusta e perché?

# Capitolo 8: Soglie e anomalie

## Obiettivo del capitolo

Alla fine di questo capitolo saprai applicare tre metodi per individuare valori anomali e capire i loro punti di forza e le loro debolezze.

## 8.1 Che cos'è un'anomalia

Un'anomalia è un evento che si discosta molto dal comportamento tipico. Non è per forza un attacco: può essere un collega che ha fatto un backup enorme. L'anomalia è un **indizio**, non una prova.

## 8.2 Tre metodi

1. **z-score**: quante deviazioni standard separano un valore dalla media. Si considera anomalo, per convenzione, oltre 3. Ha un limite: la media e la deviazione standard sono **influenzate dai valori estremi** che stai cercando.
2. **IQR (scarto interquartile)**: si prendono il primo quartile (Q1, il 25º percentile) e il terzo (Q3, il 75º). L'IQR è Q3 meno Q1. Sono anomali i valori sopra Q3 + 1,5 volte l'IQR o sotto Q1 meno 1,5 volte l'IQR.
3. **Mediana e MAD**: si usa la mediana e la **MAD**, cioè la mediana degli scarti dalla mediana. Il fattore 0,6745 rende la scala simile a quella dello z-score; si considera anomalo oltre 3,5. È il più robusto dei tre.

## 8.3 Confronto sui nostri dati

Salva come `anomalie.py`:

```
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv", parse_dates=["timestamp"])
 b = df["byte"]
```

```
 # --- metodo 1: z-score (distanza dalla media in deviazioni std.) ---
 z = (b - b.mean()) / b.std()
 print("z-score oltre 3 in valore assoluto:")
 print(df[z.abs() > 3][["id", "utente", "byte"]])
 print("z-score del valore enorme:", round(z.max(), 1))
 print()
```

```
 # --- metodo 2: IQR (scarto interquartile) ---
 q1 = b.quantile(0.25)
 q3 = b.quantile(0.75)
 iqr = q3 - q1
 alto = q3 + 1.5 * iqr
 basso = q1 - 1.5 * iqr
 print("Q1 =", round(q1), " Q3 =", round(q3), " IQR =", round(iqr))
 print("soglia bassa =", round(basso), " soglia alta =", round(alto))
 fuori = df[(b < basso) | (b > alto)]
 print("righe fuori soglia:", len(fuori))
 print(fuori["utente"].value_counts())
 print()
```

```
 # --- metodo 3: mediana e MAD (robusto) ---
 med = b.median()
 mad = (b - med).abs().median()
 zm = 0.6745 * (b - med) / mad
 print("mediana =", round(med), " MAD =", round(mad))
 print("righe con z robusto > 3.5:")
 print(df[zm > 3.5][["id", "utente", "byte"]])
```

Risultato:

```
 z-score oltre 3 in valore assoluto:
       id utente     byte
 422  423  dario  5000000
 z-score del valore enorme: 23.5
```

```
 Q1 = 35001  Q3 = 58192  IQR = 23190
 soglia bassa = 215  soglia alta = 92977
 righe fuori soglia: 3
 utente
 anna      1
 dario     1
 giulia    1
 Name: count, dtype: int64
```

```
 mediana = 47684  MAD = 11656
 righe con z robusto > 3.5:
       id utente     byte
 422  423  dario  5000000
```

Cosa impari:

- lo **z-score** trova il trasferimento da 5 milioni (z di 23,5), che è una bella conferma. Ma nota che l'anomalia stessa ha gonfiato la deviazione standard: con più valori estremi, si "coprirebbero" a vicenda;
- l'**IQR** trova tre righe, ma due appartengono a utenti normali (anna e giulia): sono **falsi positivi**, cioè allarmi su eventi innocui;
- il metodo con **mediana e MAD** trova esattamente la riga giusta.

Attenzione a non esagerare: questo è **un solo dataset**. Non significa che un metodo sia sempre il migliore, ma mostra che la scelta ha effetti reali.

## 8.4 Una lezione sulle variabili

Nessuno dei tre metodi sui byte ha trovato i 61 tentativi falliti: quei trasferimenti sono piccoli (400 byte), ma non abbastanza da scendere sotto la soglia bassa (215 byte per l'IQR). **I byte sono la variabile sbagliata per quell'attacco.** Per i tentativi di accesso serve una regola sul **numero di fallimenti nel tempo**, che userai nel capitolo 10.

Un buon rilevatore non è un'unica regola magica: è un insieme di regole, ognuna adatta a un tipo di comportamento.

## 8.5 Baseline per utente

Un altro principio: ciò che è normale per una persona può non esserlo per un'altra. Un amministratore che trasferisce molti dati è normale; un'impiegata dell'amministrazione no. Nei sistemi reali si calcola una **baseline**, cioè il comportamento tipico, per ogni utente o gruppo, e si cerca lo scostamento da quella. È un'idea che ritroverai nel Libro 15.

## 8.6 Se ti blocchi

- Se `mad` è 0 il punteggio diventa infinito e perde di senso: succede quando più della metà dei valori è identica. Serve un'altra strategia, per esempio una soglia fissa.
- Se i quartili ti confondono, ricorda: Q1 è il valore sotto cui sta il 25% dei dati, Q3 quello sotto cui sta il 75%.

## 8.7 Esercizio pratico

1. Esegui `anomalie.py`.
2. Cambia la soglia dello z-score da 3 a 2: quante righe in più compaiono? Sono innocue?
3. Cambia il fattore 1,5 dell'IQR in 3: cosa succede ai due falsi positivi?
4. Scrivi una tabella con tre colonne (metodo, cosa ha trovato, falsi positivi) e commenta quale useresti in un SOC e perché.

## Verifica del capitolo

1. Cos'è un'anomalia e perché non è una prova?
2. Perché lo z-score può essere ingannato dai valori estremi?
3. Cosa significa "falso positivo"?
4. Perché i metodi sui byte non trovano i tentativi falliti?
5. Cos'è una baseline?

# Capitolo 9: I grafici

## Obiettivo del capitolo

Alla fine di questo capitolo saprai produrre grafici con matplotlib e leggerli per individuare picchi e code.

## 9.1 Perché disegnare

I numeri dicono i dettagli, i grafici mostrano la **forma**. Un picco, una coda lunga o un buco si vedono in un secondo, mentre in una tabella si perdono.

## 9.2 Grafici senza finestre

In Ubuntu su WSL2 non sempre si apre una finestra con il grafico. Per questo useremo il metodo più semplice: **salvare il grafico in un file PNG** e aprirlo da Windows.

Salva come `grafici.py`:

```
 import matplotlib
 matplotlib.use("Agg")           # niente finestre: salva solo file
 import matplotlib.pyplot as plt
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv", parse_dates=["timestamp"])
```

```
 # 1) eventi per ora del giorno (barre)
 per_ora = df["timestamp"].dt.hour.value_counts().sort_index()
 plt.figure(figsize=(8, 4))
 plt.bar(per_ora.index, per_ora.values)
 plt.title("Eventi per ora del giorno")
 plt.xlabel("ora")
 plt.ylabel("numero di eventi")
 plt.tight_layout()
 plt.savefig("grafico_ore.png", dpi=120)
 plt.close()
```

```
 # 2) distribuzione dei byte (istogramma), senza il valore enorme
 piccoli = df[df["byte"] < 1000000]["byte"]
 plt.figure(figsize=(8, 4))
 plt.hist(piccoli, bins=30)
 plt.title("Byte per evento (senza il valore enorme)")
 plt.xlabel("byte")
 plt.ylabel("quanti eventi")
 plt.tight_layout()
 plt.savefig("grafico_byte.png", dpi=120)
 plt.close()
```

```
 # 3) falliti per ora, con la linea della soglia
 falliti = df[df["esito"] == "fallito"].set_index("timestamp")
 serie = falliti["id"].resample("h").count()
 plt.figure(figsize=(9, 4))
 plt.plot(serie.index, serie.values)
 plt.axhline(10, linestyle="--")
 plt.title("Accessi falliti per ora")
 plt.ylabel("falliti")
 plt.tight_layout()
 plt.savefig("grafico_falliti.png", dpi=120)
 plt.close()
```

```
 print("grafici salvati")
```

Le due righe iniziali (`matplotlib.use("Agg")`) dicono a matplotlib di non aprire finestre ma di scrivere solo file. Eseguilo:

```
 grafici salvati
```

Troverai tre file nella cartella: `grafico_ore.png`, `grafico_byte.png`, `grafico_falliti.png`. Per aprirli da Windows digita:

```
 explorer.exe .
```

Si apre Esplora file sulla cartella di lavoro: fai doppio clic sui file.

## 9.3 Come leggerli

- **Eventi per ora**: la forma è quella di una giornata lavorativa, concentrata tra le 8 e le 18. Cerca le barre alle ore piccole: sono gli eventi fuori orario del capitolo 6.
- **Istogramma dei byte**: una "campana" attorno a 50.000, senza il valore enorme. Se lo avessi lasciato, la campana sarebbe stata schiacciata contro il margine sinistro e quasi illeggibile: un buon motivo per **togliere gli estremi** prima di disegnare, e dichiararlo nel titolo.
- **Falliti per ora**: una linea quasi piatta con un unico picco molto alto; la linea tratteggiata è una soglia di allarme a 10.

## 9.4 Regole per grafici onesti

- dai sempre un **titolo** e le **etichette degli assi**;
- se tagli un valore, **dillo**;
- non usare un grafico per nascondere un dato scomodo;
- un grafico per ogni domanda: meglio tre semplici che uno affollato.

## 9.5 Se ti blocchi

- Non vedi i file: controlla che il comando sia stato eseguito nella cartella giusta con `ls` `*.png`.

- `explorer.exe: command not found`: apri Esplora file di Windows e digita nella barra degli indirizzi `\\wsl$`, poi cerca la cartella dell'utente Ubuntu e `lab14`.
- Messaggi sui font: possono comparire avvisi innocui, ignorali se il PNG viene creato.

## 9.6 Esercizio pratico

1. Esegui `grafici.py` e apri i tre PNG.
2. Modifica il numero di barre dell'istogramma (`bins=30`) a 10 e a 60: come cambia la lettura?
3. Aggiungi un quarto grafico: numero di eventi per utente (`df["utente"].value_counts()`).
4. Per ogni grafico scrivi una frase su **cosa ti dice** e una su **cosa non ti dice**.

## Verifica del capitolo

1. Perché si disegna un grafico oltre a guardare i numeri?
2. Perché si usa `matplotlib.use("Agg")`?
3. Perché è meglio togliere il valore estremo prima di un istogramma?
4. Come apri un file dal terminale Ubuntu in Esplora file?
5. Quali sono due regole per un grafico onesto?

# Capitolo 10: Progetto finale, il rilevatore

**misurato**

## Obiettivo del capitolo

Alla fine di questo capitolo avrai un piccolo rilevatore con tre regole e saprai misurare **quanto è bravo** con precisione e richiamo.

## 10.1 L'idea

Metti insieme tutto quello che hai imparato:

1. una regola sui **fallimenti nel tempo**;
2. una regola sui **byte anomali** (mediana e MAD);
3. una regola sul **paese insolito**.

Poi confronti ciò che il rilevatore segnala con la soluzione in `verita.csv`. Solo adesso puoi aprirlo.

## 10.2 Le quattro parole della misura

- **Vero positivo (VP)**: evento anomalo segnalato. Un successo.
- **Falso positivo (FP)**: evento innocuo segnalato. Un falso allarme, tempo perso.
- **Falso negativo (FN)**: evento anomalo non segnalato. Il peggiore: un attacco che passa.
- **Precisione**: tra gli eventi segnalati, quanti erano davvero anomali: VP diviso (VP più FP). Bassa precisione significa tanti falsi allarmi.
- **Richiamo**: tra gli eventi davvero anomali, quanti hai trovato: VP diviso (VP più FN). Basso richiamo significa che ne perdi molti.

Un'analogia: un metal detector all'aeroporto. Se suona per ogni cintura (bassa precisione), gli operatori si stancano. Se non suona per un coltello (basso richiamo), è inutile. Serve un equilibrio.

## 10.3 Il programma

Salva come `rileva.py`:

```
 import pandas as pd
```

```
 df = pd.read_csv("accessi.csv", parse_dates=["timestamp"])
 verita = set(pd.read_csv("verita.csv")["id"])
```

```
 def regola_falliti(df, soglia=10):
     """Molti accessi falliti dallo stesso IP in 10 minuti."""
     falliti = df[df["esito"] == "fallito"].set_index("timestamp")
     conta = falliti.groupby("ip")["id"].resample("10min").count()
     sospetti = {ip for (ip, _), n in conta.items() if n >= soglia}
     return set(df[df["ip"].isin(sospetti)]["id"])
```

```
 def regola_byte(df, soglia=3.5):
     """Trasferimento anomalo: z robusto (mediana e MAD)."""
     b = df["byte"]
     med = b.median()
     mad = (b - med).abs().median()
     zr = 0.6745 * (b - med) / mad
     return set(df[zr > soglia]["id"])
```

```
 def regola_paese(df):
     """Accesso riuscito da un paese diverso da IT."""
     estero = df[(df["paese"] != "IT") & (df["esito"] == "ok")]
     return set(estero["id"])
```

```
 def valuta(nome, segnalati):
     vp = len(segnalati & verita)       # veri positivi
     fp = len(segnalati - verita)       # falsi positivi
     fn = len(verita - segnalati)       # falsi negativi (anomalie mancate)
     prec = vp / (vp + fp) if (vp + fp) else 0
     ric = vp / (vp + fn) if (vp + fn) else 0
     print("%-22s VP=%3d FP=%3d FN=%3d  precisione=%.2f richiamo=%.2f"
           % (nome, vp, fp, fn, prec, ric))
```

```
 r1 = regola_falliti(df)
 r2 = regola_byte(df)
 r3 = regola_paese(df)
```

```
 valuta("1 falliti per IP", r1)
 valuta("2 byte anomali", r2)
 valuta("3 paese estero", r3)
 valuta("tutte insieme", r1 | r2 | r3)
 print()
 print("Che succede se abbasso la soglia della regola 2?")
 for s in (3.5, 2.5, 2.0):
     valuta("byte, soglia %.1f" % s, regola_byte(df, s))
```

Risultato:

```
 1 falliti per IP       VP= 61 FP=  0 FN=  2  precisione=1.00 richiamo=0.97
 2 byte anomali         VP=  1 FP=  0 FN= 62  precisione=1.00 richiamo=0.02
 3 paese estero         VP=  2 FP=  0 FN= 61  precisione=1.00 richiamo=0.03
 tutte insieme          VP= 63 FP=  0 FN=  0  precisione=1.00 richiamo=1.00
```

```
 Che succede se abbasso la soglia della regola 2?
 byte, soglia 3.5       VP=  1 FP=  0 FN= 62  precisione=1.00 richiamo=0.02
 byte, soglia 2.5       VP=  1 FP=  2 FN= 62  precisione=0.33 richiamo=0.02
 byte, soglia 2.0       VP=  1 FP=  9 FN= 62  precisione=0.10 richiamo=0.02
```

## 10.4 Come leggere il risultato

- **Regola 1 (falliti per IP)**: trova 61 degli eventi anomali, senza falsi allarmi; i due che mancano sono gli altri tipi di anomalia.
- **Regola 2 (byte)**: una sola anomalia, quella del trasferimento enorme, senza falsi allarmi.
- **Regola 3 (paese)**: l'accesso dall'estero, senza falsi allarmi.
- **Tutte insieme**: trovano tutte le 63 righe, senza falsi allarmi.

Ma c'è un **trabocchetto**: un risultato perfetto è un campanello d'allarme. Le regole sono state scritte **guardando proprio questi dati**, quindi era facile trovarle; è come ripassare un compito dopo aver letto le soluzioni. Su dati reali, con attaccanti più astuti e un traffico più confuso, i risultati sarebbero molto meno belli. Nel Libro 15 vedrai come si **separano i dati** per provare un modello su esempi mai visti.

## 10.5 Il compromesso tra precisione e richiamo

La parte finale del programma abbassa la soglia della regola 2. Osserva:

- soglia 3,5: nessun falso allarme, precisione 1,00;
- soglia 2,5: due falsi allarmi, precisione 0,33;
- soglia 2,0: nove falsi allarmi, precisione 0,10.

Il richiamo di questa regola resta basso (0,02) perché trova una sola anomalia su 63: è una regola per **un solo tipo** di evento. Abbassare la soglia non l'ha migliorata, ha solo prodotto rumore. È una lezione fondamentale del lavoro di un SOC: **una soglia più sensibile non è automaticamente migliore**, perché ogni falso allarme costa tempo a un analista reale.

## 10.6 Metti il progetto nel portfolio

Questo è un ottimo progetto da pubblicare (Libro 13, capitolo 4). Prepara un README con:

- **Problema**: trovare comportamenti anomali in un log di accessi;
- **Dati**: log inventato generato con uno script, con seme fisso;

- **Cosa ho fatto**: tre regole, metodo robusto con mediana e MAD;
- **Risultati**: precisione e richiamo di ogni regola e di tutte insieme;
- **Limiti**: dati sintetici, regole costruite guardando i dati, pochi tipi di anomalia, nessuna validazione su dati nuovi;
- **Prossimi passi**: un modello di machine learning e una validazione su dati mai visti (Libro 15).

Dichiarare i limiti con onestà **rende il progetto più credibile**, non meno.

## 10.7 Se ti blocchi

- `KeyError` su `verita`: controlla che `verita.csv` esista nella stessa cartella.
- I numeri sono diversi: rigenera i dati con `python3 genera_dati.py`, senza cambiare il seme.
- Il programma evita la divisione per zero con un `if`: se modifichi la funzione `valuta`, mantieni quel controllo.

## 10.8 Esercizio pratico

1. Esegui `rileva.py` e controlla i numeri.
2. Aggiungi una **quarta regola**: eventi riusciti tra mezzanotte e le 6 (usa `dt.hour`). Misura precisione e richiamo.
3. Cambia la soglia della regola 1 da 10 a 3 e a 30: cosa succede a precisione e richiamo? Perché?
4. Modifica `genera_dati.py` aggiungendo una **nuova anomalia** (per esempio un utente che accede alle 4 di notte da un indirizzo interno; ricorda di mettere 1 come ultimo valore della riga, così finisce in `verita.csv`) e verifica quale regola la trova. Cambia il seme (per esempio 7) e osserva se le tue regole reggono ancora.
5. Scrivi il README di progetto con le sezioni del paragrafo 10.6.

## Verifica del capitolo

1. Qual è la differenza tra falso positivo e falso negativo?
2. Cosa misura la precisione e cosa misura il richiamo?
3. Perché un risultato perfetto sui dati su cui hai scritto le regole non basta?
4. Perché abbassare la soglia non migliora automaticamente un rilevatore?
5. Quali limiti dichiareresti in un README di questo progetto?

## Conclusione

Hai imparato a leggere un file di log con Python, a filtrare e contare con pandas, a usare il tempo, a ragionare con la statistica e a **misurare** un rilevatore. È la base di ogni strumento di rilevamento moderno, compresi quelli basati su machine learning.

Nel **Libro 15** costruirai su questa base: addestramento e test, classificazione e rilevamento di anomalie con scikit-learn, e un progetto su dati pubblici.
