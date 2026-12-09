## Appendice: Glossario

- **Alert**: segnalazione generata dal sistema quando un evento sembra sospetto e richiede l'attenzione di un analista.
- **Banco di prova**: insieme di dati etichettati mai usati per l'addestramento, per confrontare le versioni in modo onesto.
- **Deriva dei dati (data drift)**: cambiamento nel tempo della distribuzione dei dati in ingresso rispetto a quelli usati per addestrare.
- **Falso negativo**: attacco reale che il sistema non segnala.
- **Falso positivo**: alert su un evento che in realtà è normale.
- **Hash (impronta)**: codice calcolato dal contenuto di un file; cambia se il file cambia.
- **Minimizzazione dei dati**: principio di raccogliere e conservare solo i dati strettamente necessari allo scopo.
- **Modalità ombra**: funzionamento in parallelo di un modello nuovo che non influenza gli alert, solo per confrontarne i risultati.
- **Pipeline**: catena di passaggi automatici che trasforma dati grezzi in risultati utilizzabili.
- **Precisione**: tra gli alert generati, la frazione che era davvero un attacco.
- **Pseudonimizzazione**: sostituzione di un identificativo con un codice, in modo che senza una chiave non si risalga alla persona.
- **PSI (Population Stability Index)**: indice che confronta due distribuzioni; vicino a zero significa stabili, valori alti significano che sono cambiate.
- **Quarantena**: area separata dove finiscono le righe scartate, con il motivo, per poterle analizzare senza perderle.
- **Richiamo**: tra gli attacchi veri, la frazione che il sistema ha trovato.
- **Rollback**: ritorno alla versione precedente quando quella nuova dà problemi.
- **Scheda del sistema**: breve documento che riassume scopo, dati, modello, prestazioni, limiti e manutenzione.
- **Schema**: descrizione di colonne, tipi e intervalli di valori ammessi in un insieme di dati.
- **Soglia**: valore del punteggio sopra il quale si genera un alert.
- **Supervisione umana**: principio per cui una persona rivede e può correggere le decisioni importanti del sistema.

## Appendice: Checklist del sistema in produzione

**Dati**

- I dati in ingresso hanno uno schema e le righe sbagliate vanno in quarantena con il motivo.
- Se gli scarti superano un limite, qualcuno viene avvisato.
- Ci sono limiti di dimensione e di numero di righe sui file in ingresso.

**Modello**

- Ogni modello ha versione, data, dati di addestramento e impronta nella scheda.
- L'impronta viene verificata prima di ogni caricamento; la scheda non è modificabile da chi esegue la pipeline.
- Esiste un registro che dice quale versione è attiva e quale è la precedente, per il rollback.

**Alert**

- Gli eventi sono strutturati, con priorità e contesto.
- La soglia è documentata e il suo effetto su precisione e richiamo è misurato.
- Le decisioni degli analisti vengono registrate come nuove etichette.

**Manutenzione**

- La deriva viene misurata con regolarità, e c'è una regola scritta per il riaddestramento.
- Il modello nuovo si confronta con quello attivo su dati mai visti prima di sostituirlo.

**Sicurezza e privacy**

- Nei log non ci sono segreti né nomi in chiaro quando basta un pseudonimo.
- I programmi hanno solo i permessi che servono.
- Le decisioni gravi non sono prese dal modello da solo: le prende una persona.

**Documentazione**

- Esiste la scheda del sistema con scopo, dati, modello, prestazioni, limiti noti e manutenzione.
- Ogni azione importante ha una persona responsabile.
