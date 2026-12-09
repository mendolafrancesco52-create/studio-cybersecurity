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

@@file comune.py@@

Crea poi `genera_dati.py`, che produce tre file: il passato (`storico.csv`), un periodo normale (`nuovo.csv`) e un periodo in cui le abitudini degli utenti sono cambiate (`nuovo_derivato.csv`, ti servirà nel capitolo 7):

@@file genera_dati.py@@

Eseguilo:

```
 python3 genera_dati.py
```

@@do python3 genera_dati.py@@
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

@@file valida.py@@

Provalo sul file normale:

@@out python3 valida.py nuovo.csv@@

Ora crea un file "sporco" aggiungendo tre righe sbagliate: la prima ha numeri impossibili, la seconda una parola al posto di un numero, la terza più tentativi falliti che tentativi totali:

```
 cp nuovo.csv nuovo_sporco.csv
 printf '9999,9999,1,0,1,0\n5,2,1,0,boh,0\n5,9,1,0,1,0\n' >> nuovo_sporco.csv
 python3 valida.py nuovo_sporco.csv
```

@@do cp nuovo.csv nuovo_sporco.csv@@
@@do printf '9999,9999,1,0,1,0\n5,2,1,0,boh,0\n5,9,1,0,1,0\n' >> nuovo_sporco.csv@@
@@out python3 valida.py nuovo_sporco.csv@@

Apri `quarantena.csv` e leggi la colonna `motivo`:

@@out cat quarantena.csv@@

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

@@file addestra.py@@

@@out python3 addestra.py@@

Guarda la scheda:

@@out cat modello_v1.json@@

Ora crea `servi.py`, che carica il modello **solo se l'impronta coincide** e calcola i punteggi:

@@file servi.py@@

@@out python3 servi.py@@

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

@@file alert.py@@

@@out python3 alert.py@@

Guarda il primo evento:

@@out head -1 eventi.jsonl@@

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
