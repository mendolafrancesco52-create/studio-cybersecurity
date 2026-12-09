# Capitolo 1: Il mercato e i ruoli

## Obiettivo del capitolo

Alla fine di questo capitolo saprai descrivere dove lavora un analista SOC, come sono fatti i ruoli di ingresso e quali strade si aprono dopo.

## 1.1 Dove si lavora

- **MSSP e fornitori di servizi gestiti** (Managed Security Service Provider): aziende che offrono monitoraggio a molti clienti. Sono spesso la porta d'ingresso più comune: ti espongono a molti ambienti e ti fanno crescere in fretta, ma hanno ritmi intensi e **turni**.
- **SOC interni** di grandi aziende (banche, assicurazioni, industria, telecomunicazioni, sanità): un solo ambiente da conoscere a fondo.
- **Società di consulenza**: progetti di sicurezza per clienti diversi.
- **Pubblica amministrazione ed enti**: CSIRT e strutture dedicate, spesso con concorsi o selezioni specifiche.
- **Piccole e medie imprese**: raramente hanno un SOC, ma cercano figure tecniche che coprono anche la sicurezza.

Per chi vive nel Nord-Ovest italiano, Milano e Torino concentrano molte opportunità, e il lavoro da remoto o ibrido esiste ma varia molto da azienda ad azienda.

## 1.2 I ruoli di ingresso

- **SOC Analyst L1 / Junior**: gestisce gli avvisi, fa il triage, apre i casi, segue i playbook (Libro 11, capitolo 8).
- **Security Analyst Junior**: ruolo più ampio, a volte con attività di vulnerabilità e configurazione.
- **Junior Incident Responder**: affianca le indagini.
- **IT Support / Help desk con orientamento sicurezza** o **sistemista junior**: una strada indiretta che dà basi molto solide (account, sistemi, reti).

I nomi variano da azienda ad azienda: leggi la **descrizione** e non solo il titolo.

## 1.3 Una giornata tipo

Controllo della coda degli avvisi, triage, indagine dei casi aperti, scrittura delle note, passaggio di consegne al turno successivo, segnalazione di falsi positivi per la taratura, formazione. Lavori **in squadra**, con procedure e ticket. Molto è ripetitivo, ma ogni tanto compare un caso vero che richiede ragionamento (Libro 12).

## 1.4 Turni e carico

Molti SOC lavorano **24 ore su 24**: turni, notti, weekend, reperibilità. È un tema da valutare con onestà: per alcune persone va bene, per altre pesa. Chiedi in colloquio come sono organizzati i turni, come si compensano e come è il carico di avvisi.

## 1.5 Dopo il livello 1

Dopo uno o due anni le strade si aprono:

- **L2 e L3**: indagini più profonde;
- **Incident response e forensics** (Libro 12);
- **Detection engineering** (Libri 7 e 11): scrivere e tarare regole;
- **Threat hunting** e **threat intelligence**;
- **Sicurezza delle applicazioni** (Libri 5 e 6), **penetration testing** (Libro 6), **cloud security**;
- **Gestione del SOC** e ruoli di coordinamento.

## 1.6 Stipendi e aspettative

I numeri variano molto per azienda, città e anzianità. Alcuni siti di annunci riportano per il ruolo di SOC analyst in Italia medie nell'ordine di qualche decina di migliaia di euro lordi annui (per esempio circa 28.000 euro su un aggregatore), ma sono indicazioni **grezze e poco affidabili**: confronta più fonti, guarda gli annunci con retribuzione indicata e chiedi in colloquio. Considera anche formazione, flessibilità, crescita e cultura aziendale, non solo la cifra.

## 1.7 Esercizio pratico

1. Cerca su almeno due siti di annunci (per esempio LinkedIn e Indeed) **cinque annunci** per ruoli di ingresso (SOC analyst junior, security analyst junior). Per ciascuno annota: azienda, tipo (MSSP, interna, consulenza), sede, turni, strumenti citati, certificazioni richieste, anni di esperienza.
2. Evidenzia le **competenze ripetute** in più annunci: sono la tua priorità.
3. Segna quali strumenti dei libri 1-12 compaiono (Wireshark, SIEM, Sysmon, Sigma, ATT&CK, Python).
4. Scrivi in tre righe che tipo di ambiente preferiresti all'inizio e perché.

## Verifica del capitolo

1. Dove lavora un analista SOC?
2. Qual è la differenza tra MSSP e SOC interno?
3. Quali ruoli di ingresso esistono?
4. Quali strade si aprono dopo il livello 1?

5. Perché le indicazioni sugli stipendi vanno prese con cautela?

# Capitolo 2: Il tuo punto di partenza

## Obiettivo del capitolo

Alla fine di questo capitolo saprai fare un bilancio onesto delle tue competenze, riconoscere quelle che vengono da altri lavori e individuare le lacune da colmare.

## 2.1 Non parti da zero

Chi cambia carriera porta con sé competenze che in sicurezza contano molto:

- **comunicazione** con persone di ogni tipo, spiegando cose complesse in modo semplice (serve nei rapporti e nelle comunicazioni d'incidente);
- **lavoro sotto pressione**, con picchi e priorità che cambiano;
- **precisione** e attenzione ai dettagli;
- **orientamento al servizio** e al cliente;
- **organizzazione**, lavoro a turni, affidabilità;
- **competenze tecniche** già maturate (per esempio con reti, strumenti web, automazioni).

Annotale: nel CV e nel colloquio sono un punto di forza, soprattutto per un ruolo da analista che deve **scrivere e comunicare bene**.

## 2.2 La mappa delle competenze

Una scheda per valutare i tuoi livelli (0 = non lo so, 1 = ne ho sentito parlare, 2 = lo so spiegare, 3 = l'ho fatto in laboratorio, 4 = lo so insegnare):

- **Reti**: TCP/IP, DNS, HTTP/TLS, firewall (Libri 1 e 4).
- **Linux e Windows**: comandi, log, permessi, processi, servizi (Libri 2 e 10).
- **Sicurezza di base**: CIA, rischio, attacchi comuni (Libro 3).
- **Analisi del traffico** (Libro 4).
- **Sicurezza web** (Libro 5).
- **Metodo e rapporti** (Libro 6).
- **Log, SIEM, regole** (Libri 7 e 11).
- **Malware, in senso difensivo** (Libro 8).
- **Crittografia e certificati** (Libro 9).
- **Active Directory e Sysmon** (Libro 10).
- **Incidenti e forense** (Libro 12).
- **Scripting** (Python e Bash).

- **Scrittura e comunicazione**.

## 2.3 Le lacune più comuni

Dopo aver letto i libri, molte persone hanno **conoscenza ma poca pratica**: sanno spiegare ma non hanno ancora fatto. Le lacune da colmare di solito sono: pratica su casi reali o realistici (laboratori), uso quotidiano di un SIEM, scrittura di regole, confidenza con i log di produzione e velocità nel triage.

## 2.4 Come si colma una lacuna

- **un obiettivo preciso** (per esempio "scrivere cinque regole Sigma");
- **una risorsa gratuita** (laboratorio, documentazione, video);
- **un elemento di prova** (un progetto, una nota, un rapporto);
- **una scadenza**;
- **una verifica**: spiegarlo a qualcuno o scriverlo come se lo insegnassi.

## 2.5 Esercizio pratico

1. Compila la scheda del paragrafo 2.2 con il livello onesto per ciascuna voce.
2. Scrivi **cinque competenze trasferibili** dal tuo lavoro attuale e un esempio concreto per ciascuna ("ho gestito..., risolto..., spiegato...").
3. Scegli **tre lacune** e per ciascuna scrivi l'obiettivo, la risorsa, l'elemento di prova e la scadenza.
4. Confronta la tua scheda con le competenze ripetute negli annunci del capitolo 1: quali due colmeresti per prime?

## Verifica del capitolo

1. Quali competenze di altri lavori sono utili in un SOC?
2. Perché la comunicazione conta in un ruolo da analista?
3. Qual è la lacuna più comune dopo aver letto molto?
4. Come si definisce un obiettivo per colmare una lacuna?
5. Perché serve un elemento di prova?

# Capitolo 3: Le certificazioni

## Obiettivo del capitolo

Alla fine di questo capitolo saprai scegliere quali certificazioni valgono la pena, quando prepararle e come evitare spese inutili.

## 3.1 A cosa servono

Una certificazione **non sostituisce l'esperienza**, ma: aiuta a superare i filtri automatici dei selezionatori, dimostra un impegno e una base comune di conoscenze, e dà una struttura di studio. Per chi cambia carriera è spesso utile **una** certificazione ben scelta, accompagnata da un portfolio di progetti.

## 3.2 Le principali per un ruolo SOC

- **CompTIA Security+**: base generale di sicurezza, molto riconosciuta come primo titolo. Il prezzo dell'esame è nell'ordine di alcune centinaia di dollari (alcune fonti recenti indicano circa 400-450 dollari: controlla sul sito ufficiale di CompTIA, che aggiorna prezzi e versioni).
- **CompTIA CySA+**: orientata all'analisi e al rilevamento.
- **Blue Team Level 1 (BTL1)**: certificazione molto pratica di Security Blue Team, con un esame di laboratorio, apprezzata per il lavoro da difensore. Il costo è nell'ordine di alcune centinaia di sterline: verifica sul sito ufficiale.
- **Microsoft SC-200** (Security Operations Analyst): per chi lavora con strumenti di sicurezza Microsoft; i materiali di studio ufficiali su Microsoft Learn sono gratuiti, l'esame è a pagamento.
- **eJPT** (INE): introduzione pratica al penetration testing (Libro 6).
- **GIAC** (come GCIH, GCIA, GCFA): molto stimate ma costose, di solito con il supporto dell'azienda.
- **Certificazioni dei prodotti** (Splunk, Elastic, strumenti di EDR): utili se l'azienda li usa.
- **ISC2 Certified in Cybersecurity (CC)**: certificazione di livello introduttivo. In passato ISC2 ha offerto esame e corso gratuiti con un programma promozionale: **controlla se è ancora attivo**.

## 3.3 Come scegliere

1. **Guarda gli annunci** che ti interessano (capitolo 1): quali certificazioni nominano?
2. **Valuta il costo totale**: esame, corsi, eventuali ripetizioni, rinnovo e crediti di formazione continua.
3. **Valuta il tipo di prova**: a scelta multipla (teorica) o di laboratorio (pratica).

4. **Una alla volta**: non collezionare certificazioni prima di avere esperienza.
5. **Chiedi all'azienda** se le finanzia, una volta assunto.

## 3.4 Preparare senza spendere troppo

- usa **le fonti gratuite**: materiali ufficiali, documentazione, i tuoi libri e laboratori;
- fai **esami di prova** e rivedi gli argomenti deboli;
- **evita i "dump"** (raccolte di domande trapelate dagli esami): violano i regolamenti, possono farti revocare la certificazione e non ti insegnano nulla;
- cerca **sconti e offerte** ufficiali (studenti, promozioni stagionali), sempre da canali ufficiali;
- pianifica la data: una scadenza aiuta a studiare con continuità.

## 3.5 Esercizio pratico

1. Per tre certificazioni (per esempio Security+, BTL1 e SC-200) crea una tabella con: argomenti, tipo di esame, costo attuale (sul sito ufficiale), durata di validità, quante tue competenze dei libri 1-12 coprirebbe.
2. Scegli **la prima** e scrivi perché.
3. Crea un piano di studio di otto settimane con un'ora al giorno: settimane per argomento, giorni di ripasso, data dell'esame di prova.
4. Indica come finanzieresti l'esame (risparmio, offerte, azienda).

## Verifica del capitolo

1. A cosa serve una certificazione e cosa non fa?
2. Quali certificazioni sono utili per un ruolo SOC?
3. Perché non si usano i "dump" delle domande?
4. Come scegli la prima certificazione?
5. Quali costi, oltre all'esame, vanno considerati?

# Capitolo 4: Il portfolio

## Obiettivo del capitolo

Alla fine di questo capitolo saprai costruire un portfolio difensivo credibile, con progetti dai tuoi laboratori, ripuliti da dati sensibili e spiegati bene.

## 4.1 Perché conta

Un selezionatore vede decine di candidati con le stesse parole nel CV. Un portfolio mostra **cosa sai fare davvero**: come ragioni, come scrivi, come documenti. È particolarmente prezioso per chi non ha ancora esperienza in un ruolo di sicurezza.

## 4.2 Cosa metterci

Dai tuoi libri puoi ricavare progetti concreti:

- **regole di rilevamento** scritte e provate (Libri 7, 10 e 11): scheda del caso d'uso, regola Wazuh o Sigma, prove, taratura;
- **rapporti**: un rapporto di analisi di un campione di prova (Libro 8, capitolo 8) o un rapporto d'incidente simulato (Libro 12, capitolo 9);
- **timeline e indagini** su dati inventati o su casi di laboratorio pubblici (Libro 12);
- **script difensivi** in Python (rilevatori di log, calcolo della precisione, timeline);
- **laboratorio documentato**: l'architettura del tuo laboratorio (Wazuh, AD, VM) con schema e descrizione;
- **write-up** di stanze e sfide, nel rispetto delle regole delle piattaforme (spesso è vietato pubblicare le soluzioni di sfide attive);
- **note di studio** pubbliche e sintetiche.

## 4.3 Regole d'oro

- **niente dati reali**: nessun log, indirizzo, nome o credenziale di aziende o persone vere. Usa dati inventati o di laboratorio;
- **niente contenuti riservati** di datori di lavoro attuali o passati;
- **niente istruzioni offensive** operative: mostra come si rileva e come si previene;
- **rispetta le licenze** dei progetti che citi;
- **un progetto = un problema, una soluzione, una prova, una lezione**.

## 4.4 Come presentarlo

Un profilo su **GitHub** (o un sito semplice) con pochi progetti curati. Ogni progetto ha un **README** con questa struttura:

```
 # Titolo del progetto
 ## Problema
 Cosa volevo rilevare o capire, e perche' conta.
 ## Contesto e dati
 Laboratorio usato; dati inventati o di laboratorio.
 ## Cosa ho fatto
 Passi principali, strumenti, regole.
 ## Risultati
 Cosa ha funzionato, misure (per esempio precisione).
 ## Limiti e prossimi passi
 Cosa non copre, come lo migliorerei.
 ## Riferimenti
 Documentazione, tecniche ATT&CK.
```

Scrivi in modo chiaro e breve, con schermate ripulite e file ordinati. Un progetto piccolo ma curato vale più di dieci abbozzati.

## 4.5 Esercizio pratico

1. Scegli **tre progetti** dai tuoi libri (per esempio la regola di brute force SSH con Wazuh, il rapporto d'incidente simulato, la timeline con lo script Python).
2. Per ciascuno crea una cartella con un **README** seguendo la struttura del paragrafo 4.4 e controlla che non ci siano dati reali.
3. Crea un account **GitHub** (o usa il tuo) e pubblica i tre progetti **solo dopo averli riletti** per cercare dati sensibili.
4. Scrivi un breve **profilo** (tre righe) in cima alla pagina: chi sei, cosa stai imparando, cosa cerchi.
5. Chiedi a una persona fidata di leggerli: capisce cosa hai fatto e perché?

## Verifica del capitolo

1. Perché un portfolio è importante per chi non ha esperienza?
2. Quali progetti possono entrarci?
3. Quali dati non vanno mai pubblicati?
4. Quali sezioni ha il README di un progetto?
5. Perché meglio pochi progetti curati?

# Capitolo 5: CV e profilo online

## Obiettivo del capitolo

Alla fine di questo capitolo avrai un CV mirato e un profilo LinkedIn coerente, che raccontano la tua transizione in modo credibile.

## 5.1 Il CV in una pagina

Per un ruolo di ingresso, **una pagina** (due al massimo), chiara, in italiano o in inglese secondo l'annuncio. Struttura consigliata:

1. **Intestazione**: nome, città, contatti, link a LinkedIn e GitHub.
2. **Profilo** (tre righe): chi sei, cosa cerchi, cosa porti.
3. **Competenze tecniche**: raggruppate (reti, sistemi, SIEM e rilevamento, scripting, strumenti).
4. **Progetti** (con link): i tre del capitolo 4, con una riga di risultato ciascuno.
5. **Formazione e certificazioni**: con date e stato (conseguita, in corso).
6. **Esperienza lavorativa**: con risultati concreti e competenze trasferibili.
7. **Lingue**.

## 5.2 Parlare di risultati

Per ogni voce usa **verbo + cosa + risultato**, con numeri quando ci sono. Esempi (da adattare ai tuoi fatti reali):

- "Ho costruito un laboratorio SIEM con Wazuh e tre macchine, scrivendo una regola per rilevare il brute force SSH con precisione del 100% sui dati di prova."
- "Ho scritto un rilevatore in Python per il password spraying su log di Windows e ne ho documentato i falsi positivi."
- "Ho gestito situazioni di alta pressione con clienti, spiegando problemi tecnici in modo chiaro."

**Sii preciso e onesto**: scrivi solo ciò che sai spiegare e dimostrare in colloquio. Esagerare è il modo più rapido per perdere credibilità.

## 5.3 Adattare il CV

Per ogni candidatura, **rileggi l'annuncio** e adatta l'ordine e le parole: se chiede "SIEM" e "Sigma", mettile in evidenza (se le hai davvero usate). Molte aziende usano sistemi automatici che cercano le parole chiave dell'annuncio.

## 5.4 LinkedIn

- **foto** curata e **titolo** chiaro (per esempio "Aspirante SOC Analyst | Rilevamento e risposta agli incidenti");
- **sintesi** di quattro o cinque righe sulla tua transizione e su ciò che hai costruito;
- **competenze** realistiche;
- **progetti** e **link** al portfolio;
- **attività**: condividere brevi note di studio (senza dati sensibili), commentare con garbo, seguire aziende e persone del settore;
- **impostazioni** di privacy e di segnalazione ai selezionatori (la funzione "aperto a nuove opportunità").

## 5.5 Attenzione alla riservatezza

Se sul tuo profilo ci sono datori di lavoro attuali, **non scrivere informazioni riservate** e non criticare l'azienda. Cura anche la tua **presenza online**: i selezionatori cercano il tuo nome, e quello che pubblichi parla di te.

## 5.6 Esercizio pratico

1. Scrivi il tuo **CV di una pagina** seguendo la struttura del paragrafo 5.1.
2. Prendi **un annuncio** del capitolo 1 e crea una versione **adattata**: cosa sposti e perché.
3. Scrivi il **titolo e la sintesi** del tuo LinkedIn.
4. Chiedi un parere a una persona di fiducia o a un contatto del settore e annota tre miglioramenti.
5. Controlla che in CV e profilo **non compaiano dati riservati** e che ogni affermazione sia verificabile.

## Verifica del capitolo

1. Quali sezioni ha un buon CV per un ruolo di ingresso?
2. Come si descrive un risultato?
3. Perché si adatta il CV a ogni annuncio?
4. Cosa conviene mettere nel titolo di LinkedIn?
5. Perché non si esagerano le competenze?

# Capitolo 6: Cercare lavoro

## Obiettivo del capitolo

Alla fine di questo capitolo avrai un metodo ordinato per cercare e candidarti, senza disperderti, e sapere come usare la rete di contatti.

## 6.1 I canali

- **Siti di annunci**: LinkedIn, Indeed, InfoJobs e simili; imposta **avvisi** per parole chiave ("SOC analyst", "security analyst junior", "incident response junior").
- **Pagine "Lavora con noi"** di aziende di cybersecurity, società di consulenza, MSSP e grandi aziende.
- **Agenzie per il lavoro** e società di selezione specializzate in IT.
- **Contatti diretti**: persone incontrate in eventi, comunità o piattaforme.
- **Programmi per giovani talenti** e **stage**: ne esistono di aziende e di enti; controlla requisiti e limiti di età.

## 6.2 Un metodo ordinato

Tieni un **foglio di calcolo** delle candidature con colonne: azienda, ruolo, data, link, stato (inviata, colloquio, risposta, rifiuto), contatto, note, prossimo passo, data di follow-up. Questo ti evita di perdere il filo e ti mostra i progressi.

Obiettivo realistico: **un numero costante di candidature mirate** (per esempio cinque a settimana) più qualche contatto diretto, e non cinquanta invii a pioggia.

## 6.3 La rete

Il lavoro si trova spesso attraverso le persone. Occasioni:

- **comunità** online e locali di sicurezza (gruppi su LinkedIn, Discord e Telegram specializzati, meetup);
- **eventi e conferenze** di cybersecurity in Italia e online: spesso con partecipazione gratuita o agevolata e opportunità di contatto;
- **CTF e competizioni** (Libro 6, capitolo 6): fanno conoscere persone e dimostrano passione;
- **mentori**: chiedi consigli, non un lavoro. "Posso farti due domande sul tuo percorso?" funziona meglio di "mi assumi?";
- **gruppi di studio** con altre persone che preparano le stesse certificazioni.

## 6.4 Il messaggio di candidatura

Una breve lettera o un messaggio (cinque righe) che dica: **chi sei**, **perché questo ruolo e questa azienda**, **cosa hai costruito** (con un link) e **cosa offri**. Evita frasi generiche: una riga specifica sull'azienda (un loro rapporto, un servizio) fa la differenza.

## 6.5 Gestire i rifiuti

Nelle selezioni per ruoli di ingresso i rifiuti sono **la norma**, non un giudizio su di te. Dopo ogni colloquio annota: cosa è andato bene, cosa no, quale domanda non sapevi. È un'ottima base per migliorare. Se puoi, chiedi un **feedback** con garbo.

## 6.6 Attenzione alle truffe

Diffida di offerte che chiedono **soldi** per iniziare, **documenti o dati bancari** prima di un contratto, o promettono guadagni facili. Un'offerta autentica non ti fa pagare per lavorare. Verifica sempre l'azienda sul suo sito e sui canali ufficiali.

## 6.7 Esercizio pratico

1. Crea il **foglio di calcolo** delle candidature con le colonne del paragrafo 6.2.
2. Imposta **tre avvisi** su due siti.
3. Elenca **cinque aziende** che ti interessano e per ciascuna trova la pagina delle candidature e un loro contenuto recente (articolo, rapporto).
4. Scrivi un **messaggio di candidatura** di cinque righe per una di esse.
5. Trova **due comunità o eventi** a cui partecipare questo mese e scrivi cosa vuoi imparare o chi vuoi conoscere.

## Verifica del capitolo

1. Quali canali usi per cercare lavoro?
2. Perché tieni un foglio di calcolo delle candidature?
3. Come si usa la rete di contatti senza chiedere subito un lavoro?
4. Cosa contiene un buon messaggio di candidatura?
5. Quali segnali indicano una truffa?

# Capitolo 7: Il colloquio tecnico

## Obiettivo del capitolo

Alla fine di questo capitolo saprai affrontare le domande tecniche tipiche di un colloquio per analista SOC, con un metodo per rispondere anche quando non sai tutto.

## 7.1 Cosa vogliono capire

Per un ruolo di ingresso non si aspettano che tu sappia tutto, ma che tu abbia **basi solide**, **ragioni in modo ordinato**, **comunichi con chiarezza** e **abbia voglia di imparare**. Spesso ti propongono uno **scenario** e guardano come ragioni.

## 7.2 Domande di base e risposte guida

- **Cos'è il three-way handshake di TCP?** SYN, SYN-ACK, ACK: stabilisce la connessione prima dello scambio dei dati (Libro 1).
- **Differenza tra IDS e IPS?** L'IDS rileva e avvisa, l'IPS può anche bloccare (Libro 4).
- **Cosa succede quando digiti un indirizzo nel browser?** Risoluzione DNS, connessione TCP, handshake TLS, richiesta HTTP, risposta (Libri 1, 4 e 9).
- **Cosa sono gli eventi 4624 e 4625?** Accesso riuscito e fallito; si guardano anche il tipo di accesso e l'origine (Libro 10).
- **Cos'è un falso positivo e come lo gestisci?** Un avviso su un evento non malevolo; lo si documenta, si tara la regola e si controlla di non perdere casi veri (Libro 11).
- **Differenza tra hash, cifratura e firma?** L'hash è un'impronta a senso unico, la cifratura protegge la riservatezza ed è reversibile con la chiave, la firma garantisce origine e integrità (Libro 9).
- **Cos'è MITRE ATT&CK e come lo usi?** Un catalogo di tattiche e tecniche; serve a descrivere ciò che osservi e a vedere le lacune di rilevamento (Libro 7).
- **Cosa fai se un account amministratore accede da un paese insolito alle tre di notte?** Metodo di triage: contesto, verifica con altri log, decisione, eventuale escalation e contenimento (capitolo 8 del Libro 11 e Libro 12).

## 7.3 Il metodo per rispondere

1. **Ripeti la domanda** con parole tue per essere sicuro di capire.
2. **Struttura** la risposta: definizione, esempio, collegamento con il lavoro.
3. **Se non sai**, dillo con onestà e **ragiona ad alta voce**: "Non ricordo il dettaglio, ma partirei da... e cercherei...". Capiscono che sai ragionare.
4. **Usa un esempio** dai tuoi laboratori: "Nel mio laboratorio ho...".
5. **Fai domande** quando uno scenario è ambiguo.

## 7.4 Gli scenari

Esempi di scenari tipici:

- "Hai un avviso di cinque accessi falliti seguiti da un accesso riuscito. Cosa fai?"
- "Un utente segnala una mail sospetta. Quali passi?"
- "Un computer comunica con un indirizzo noto come malevolo. Come procedi?"
- "Come ridurresti i falsi positivi di una regola?"

Struttura di risposta: **capire** il contesto, **verificare** con più fonti, **decidere** con una motivazione, **agire** secondo procedura, **documentare** e **migliorare**.

## 7.5 Cosa evitare

- inventare risposte o fingere di sapere;
- proporre azioni drastiche senza coinvolgere altri;
- parlare male di ex datori di lavoro;
- **provare cose su sistemi non tuoi** per "dimostrare" qualcosa;
- rispondere con un monologo senza controllare se l'interlocutore ti segue.

## 7.6 Esercizio pratico

Salva questo programma come `quiz.py`. È un piccolo gioco di carte per allenarti: ti mostra una domanda, tu rispondi a voce, poi leggi la risposta guida e ti dai il punteggio.

```
 import random
```

```
 domande = [
     ("Cos'e' il three-way handshake di TCP?",
      "SYN, SYN-ACK, ACK: stabilisce la connessione."),
     ("Che differenza c'e' tra IDS e IPS?",
      "L'IDS rileva e avvisa, l'IPS puo' anche bloccare."),
     ("Cosa indicano gli eventi Windows 4624 e 4625?",
      "Accesso riuscito e accesso fallito."),
     ("Cos'e' un falso positivo?",
      "Un avviso su un evento che non e' malevolo."),
     ("Perche' si usa l'hash per verificare un file?",
      "Se un solo bit cambia, cambia tutta l'impronta."),
 ]
```

```
 random.shuffle(domande)
 punti = 0
 for d, r in domande:
     print("\nDOMANDA:", d)
     input("Pensa alla risposta e premi Invio...")
     print("RISPOSTA GUIDA:", r)
     ok = input("L'avevi detta giusta? (s/n) ").strip().lower()
     if ok == "s":
         punti += 1
```

```
 print("\nPunteggio: %d su %d" % (punti, len(domande)))
```

Eseguilo con `python3 quiz.py`. Poi:

1. **aggiungi almeno quindici domande** tue prendendole dalle verifiche dei libri;
2. ripeti il gioco finché non superi l'80%;
3. registra **a voce** la risposta a tre scenari del paragrafo 7.4 e riascoltati: sei chiaro? usi esempi?
4. fai una **simulazione di colloquio** con una persona, o con me: puoi chiedermi di farti domande e darti un feedback.

## Verifica del capitolo

1. Cosa vogliono capire in un colloquio per un ruolo di ingresso?
2. Qual è il metodo per rispondere a una domanda che non conosci?
3. Come si struttura la risposta a uno scenario?
4. Perché è utile citare un esempio dai propri laboratori?
5. Quali comportamenti vanno evitati?

# Capitolo 8: Il colloquio comportamentale e

**la comunicazione**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai rispondere alle domande sul tuo modo di lavorare con il metodo STAR e preparare le tue domande all'azienda.

## 8.1 Perché esiste

Un SOC è un lavoro di **squadra**, con stress, turni e responsabilità. Le domande comportamentali verificano come ti comporti con colleghi, errori, pressione e imprevisti.

## 8.2 Il metodo STAR

Racconta un episodio reale in quattro passi:

- **S**ituazione: il contesto, in una frase;
- **T**ask (compito): cosa dovevi fare;
- **A**zione: cosa hai fatto **tu**, in concreto;
- **R**isultato: cosa è successo, con numeri se possibili, e cosa hai imparato.

Esempio (da adattare alla tua esperienza reale): "Durante un periodo di grande affluenza, un cliente era molto arrabbiato per un problema che non dipendeva da me (S). Dovevo calmare la situazione e trovare una soluzione (T). Ho ascoltato, ho spiegato le opzioni in modo semplice e ho coinvolto un collega competente (A). Il cliente ha accettato e ha scritto un riscontro positivo; ho imparato quanto conti spiegare con calma (R)."

## 8.3 Domande tipiche

- "Parlami di un momento in cui hai lavorato sotto pressione."
- "Racconta di un errore che hai fatto e cosa hai imparato."
- "Come impari qualcosa di nuovo?" (usa il tuo percorso: libri, laboratori, progetti.)
- "Perché vuoi lavorare in sicurezza, e perché in questo ruolo?"
- "Come gestisci un disaccordo con un collega?"
- "Come ti comporti con informazioni riservate?"
- "Come gestisci i turni e la stanchezza?"

## 8.4 Parlare della transizione

Sii **chiaro e positivo**: spiega perché cambi percorso, cosa hai fatto per prepararti (libri, laboratori, progetti), e come le tue esperienze precedenti ti aiutano. Evita di descrivere il passato come tempo perso: ogni lavoro ti ha dato qualcosa che serve.

## 8.5 Le tue domande

Alla fine ti chiederanno se hai domande. Prepara quelle che mostrano interesse e ti danno informazioni utili:

- Com'è organizzato il team e i turni? Quanti avvisi gestisce un analista in un turno?
- Come funziona la formazione nei primi mesi? C'è un affiancamento?
- Quali strumenti si usano (SIEM, EDR, ticketing)?
- Come si cresce da livello 1 a livello 2?
- Come misurate il successo di un analista?
- Come gestite il carico e la stanchezza nei turni di notte?

## 8.6 L'etica nel lavoro

Come analista vedi dati sensibili e hai accessi privilegiati. Il tuo valore professionale poggia su **riservatezza**, **onestà** (anche nel segnalare i tuoi errori) e **rispetto delle procedure**. È un punto che molti selezionatori verificano.

## 8.7 Esercizio pratico

1. Prepara **cinque storie STAR** dal tuo lavoro e dai tuoi progetti: pressione, errore, apprendimento, collaborazione, risoluzione di un problema.
2. Scrivi la tua risposta a "Perché vuoi lavorare in sicurezza?" in **un minuto** (circa 150 parole) e riascoltala.
3. Scrivi la **spiegazione della tua transizione** in tre frasi.
4. Prepara **cinque domande** per l'azienda.
5. Fai una prova di colloquio completo (tecnico e comportamentale) con una persona di fiducia e chiedi un feedback su chiarezza, onestà e sicurezza di sé.

## Verifica del capitolo

1. A cosa servono le domande comportamentali?
2. Cosa significano le lettere di STAR?
3. Come presenti la tua transizione di carriera?
4. Quali domande fai all'azienda alla fine?
5. Perché riservatezza e onestà contano in un SOC?

# Capitolo 9: I primi mesi e la crescita

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come affrontare i primi novanta giorni in un SOC e come costruire la tua crescita nel tempo.

## 9.1 I primi trenta giorni

- **ascolta e osserva**: impara le procedure, gli strumenti, i clienti o i sistemi;
- **fai domande** e **prendi appunti** (un quaderno personale è prezioso);
- **segui i playbook** con attenzione e non improvvisare;
- **accetta il ritmo**: all'inizio sei lento, e va bene;
- **impara a lasciare note chiare** nei ticket e nei passaggi di consegne;
- **chiedi un affiancamento** per i casi complessi.

## 9.2 Giorni 30-90

- gestisci **da solo** i casi più comuni;
- **proponi miglioramenti** (una regola rumorosa, un playbook chiaro);
- **impara un'area** più a fondo (per esempio un tipo di avviso frequente);
- **chiedi un feedback** regolare al responsabile;
- tieni un **registro di ciò che hai imparato**.

## 9.3 Errori da evitare

- nascondere un errore: segnalalo subito, **la fiducia nasce dalla trasparenza**;
- agire da solo su azioni rischiose;
- fidarsi ciecamente degli strumenti o, al contrario, ignorare gli avvisi per stanchezza;
- trascurare i **passaggi di consegne**, che sono la causa di molti problemi;
- smettere di studiare.

## 9.4 Gestire turni, stress e stanchezza

Il lavoro in un SOC può essere stancante. Qualche abitudine: **sonno regolare**, pause vere, alimentazione e movimento, **confini** chiari tra lavoro e vita privata, parlare con il responsabile se il carico è eccessivo. Prenditi cura di te: una persona stanca commette più errori, e questo è un rischio di sicurezza.

## 9.5 Crescere

Opzioni di specializzazione (capitolo 1): incident response, detection engineering, threat hunting, threat intelligence, sicurezza applicativa, penetration testing, cloud. Scegli osservando cosa ti appassiona nel lavoro quotidiano. Una regola pratica: **una specializzazione alla volta**, con un progetto ogni trimestre che la dimostri.

## 9.6 Imparare per sempre

Il campo cambia di continuo. Abitudini che funzionano:

- **una fonte quotidiana** breve (un blog di sicurezza, un rapporto, una newsletter);
- **un laboratorio al mese**;
- **un progetto personale** all'anno;
- **condividere** ciò che impari (scrivere ti obbliga a capire);
- **una comunità** in cui fare domande e rispondere.

## 9.7 Esercizio pratico

1. Scrivi il **piano dei primi novanta giorni** che vorresti avere in un nuovo lavoro: obiettivi a 30, 60 e 90 giorni.
2. Crea il tuo **quaderno del lavoro** con una pagina modello: data, caso, cosa ho fatto, cosa ho imparato, cosa non ho capito.
3. Elenca **cinque abitudini** per gestire stanchezza e stress, realistiche per la tua vita.
4. Scegli una **specializzazione** e scrivi: perché, cosa studieresti nei primi sei mesi, quale progetto faresti.

## Verifica del capitolo

1. Come si affrontano i primi trenta giorni?
2. Perché è importante segnalare subito un errore?
3. Perché i passaggi di consegne sono critici?
4. Quali specializzazioni esistono dopo il livello 1?
5. Quali abitudini aiutano a imparare nel tempo?

# Capitolo 10: Il tuo piano personale e la

**conclusione della serie**

## Obiettivo del capitolo

Alla fine di questo capitolo avrai un piano personale a dodici mesi, una routine di studio sostenibile e una visione d'insieme di tutto il percorso.

## 10.1 Il piano a dodici mesi

Un esempio di struttura, da adattare ai tuoi tempi (circa un'ora al giorno):

- **Mesi 1-2**: consolidare le basi (ripasso dei Libri 1-4 con le verifiche) e rifare gli esercizi che ti hanno dato più difficoltà.
- **Mesi 3-4**: sicurezza e difesa (Libri 7, 10, 11): laboratorio Wazuh e Active Directory, prime regole tue.
- **Mesi 5-6**: incidenti e portfolio (Libro 12): timeline, rapporto simulato, tre progetti pubblicati.
- **Mesi 7-8**: prima certificazione (capitolo 3) e CV con LinkedIn pronti.
- **Mesi 9-12**: candidature regolari, colloqui, nuovi progetti, comunità.

Non è una gara: se un mese salta, riprendi dal successivo. La continuità conta più dell'intensità.

## 10.2 Una routine sostenibile

- **un'ora al giorno**, in un orario fisso, con un obiettivo piccolo e chiaro per sessione;
- **blocchi da 10-15 minuti** con pause brevi, che funzionano bene per mantenere l'attenzione;
- **un'azione di chiusura**: annotare cosa hai fatto e cosa farai domani;
- **un giorno più leggero** a settimana (ripasso, lettura);
- **una revisione mensile** del piano.

## 10.3 La mappa dei 13 libri

1. **Reti**: come comunicano i computer.
2. **Linux**: il sistema su cui si lavora.
3. **Fondamenti di sicurezza**: rischi, difese e principi.
4. **Analisi del traffico e reti avanzate**: vedere cosa passa nella rete.
5. **Sicurezza delle applicazioni web**: difendere le applicazioni.
6. **Penetration testing**: il metodo, l'etica e i rapporti.

7. **Difesa e monitoraggio (SOC)**: log, rilevamento e incidenti.
8. **Analisi del malware**: studiare i programmi dannosi in sicurezza.
9. **Crittografia**: fiducia e protezione dei dati.
10. **Windows, Active Directory e log di sicurezza**: l'ambiente aziendale.
11. **SIEM e rilevamento pratico**: regole, taratura e triage.
12. **Indagine e risposta agli incidenti**: prove, timeline e rapporto.
13. **Carriera SOC**: come arrivare al lavoro.

## 10.4 Cosa fare quando ti blocchi

- **ripassa le basi**: spesso il problema nasce da un concetto precedente;
- **riduci il passo**: scomponi in parti più piccole;
- **cambia modalità**: scrivi, disegna, spiega a voce;
- **chiedi aiuto** a una comunità o a me;
- **riposa**: una pausa vale più di un'ora di frustrazione.

## 10.5 Esercizio pratico

1. Scrivi il tuo **piano a dodici mesi** con obiettivi mensili, un progetto da pubblicare ogni trimestre, la data della prima certificazione e un numero di candidature a settimana nella fase finale.
2. Definisci la tua **routine**: orario, luogo, durata, primo gesto (per esempio aprire il quaderno) e gesto finale.
3. Crea una **pagina di bilancio** da aggiornare ogni mese: cosa ho imparato, cosa ho prodotto, cosa mi ha bloccato, obiettivo del mese successivo.
4. Rileggi la tua **scheda delle competenze** del capitolo 2: cosa è cambiato?
5. Scrivi una **lettera a te stesso tra un anno**: dove vorresti essere e cosa avrai fatto per arrivarci.

## Verifica del capitolo

1. Come è strutturato il tuo piano a dodici mesi?
2. Perché la continuità conta più dell'intensità?
3. Cosa fai quando ti blocchi?
4. Qual è l'ordine dei libri e a cosa serve ognuno?
5. Qual è il tuo prossimo passo concreto per questa settimana?

## Conclusione della serie

Sei partito dalle basi delle reti e di Linux e hai attraversato sicurezza, applicazioni web, metodo, difesa, malware, crittografia, Windows e Active Directory, SIEM e risposta agli incidenti, fino alla ricerca di lavoro. Hai costruito un percorso solido, e soprattutto hai un metodo: **leggere, provare, documentare, spiegare**.

Ricorda i tre principi che ti accompagnano dall'inizio: **agire sempre con autorizzazione** (solo su sistemi tuoi, di laboratorio o autorizzati per iscritto), **difendere e non nuocere**, e **imparare con costanza**. La competenza si costruisce a piccoli passi, e tu ne hai già fatti molti.

Se vuoi continuare, il passo successivo è la pratica: laboratori guidati, un SIEM tutto tuo, una certificazione, i primi colloqui. E io posso aiutarti a rileggere un CV, preparare i colloqui, ripassare un argomento o scrivere le risposte alle verifiche dei libri.
