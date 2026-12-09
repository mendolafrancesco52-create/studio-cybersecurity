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

@@file metriche.py@@

@@out python3 metriche.py@@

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

@@file deriva.py@@

Prima su un periodo normale:

@@out python3 deriva.py nuovo.csv@@

Poi sul periodo in cui le abitudini sono cambiate:

@@out python3 deriva.py nuovo_derivato.csv@@

Nel secondo caso `tentativi` e `ore_notte` risultano in deriva, mentre le altre feature restano stabili: gli utenti ora fanno più tentativi e anche di notte. Ora misura l'effetto sul modello con `prestazioni.py`:

@@file prestazioni.py@@

@@out python3 prestazioni.py nuovo.csv@@
@@out python3 prestazioni.py nuovo_derivato.csv@@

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

@@file riaddestra.py@@

@@out python3 riaddestra.py@@

Crea `confronto.py`, che prova v1 e v2 su dati nuovi generati con un seme diverso:

@@file confronto.py@@

@@out python3 confronto.py@@

La v2 produce meno alert falsi (precisione più alta) e perde qualche attacco in più (richiamo un po' più basso): è un compromesso, non una vittoria netta. Spetta a te e al SOC decidere se va bene. Se decidi di sì, usa `promuovi.py`:

@@file promuovi.py@@

@@out python3 promuovi.py promuovi v2@@

Tornare indietro è un solo comando:

@@out python3 promuovi.py rollback@@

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

@@file manomissione.py@@

@@out python3 manomissione.py@@

**B. Pseudonimi nei log.** La chiave segreta viene da una variabile d'ambiente, non dal codice (qui c'è un valore d'esempio solo per il laboratorio):

@@file privacy.py@@

@@out python3 privacy.py@@

**C. Limiti sugli input.** Il programma rifiuta file troppo grandi o con troppe righe:

@@file limiti.py@@

@@out python3 limiti.py@@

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

@@file pipeline.py@@

Ora fai girare la pipeline su tre file. Prima il periodo normale:

@@out python3 pipeline.py nuovo.csv@@

Poi quello con le nuove abitudini: guarda `alert` e `deriva`:

@@out python3 pipeline.py nuovo_derivato.csv@@

Poi quello con le tre righe sbagliate: guarda `scartate`:

@@out python3 pipeline.py nuovo_sporco.csv@@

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
