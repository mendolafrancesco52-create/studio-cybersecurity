# Capitolo 1: Che cos'è il penetration testing

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare cos'è un penetration test, in cosa differisce da altre verifiche di sicurezza e perché è un lavoro che si fa **solo con un'autorizzazione**.

## 1.1 Una definizione semplice

Un **penetration test** (o *pentest*) è una verifica di sicurezza **autorizzata e pianificata**: dei professionisti cercano le debolezze di un sistema, di un'applicazione o di un'organizzazione, come farebbe un malintenzionato, ma con regole concordate, per poi **riferire cosa hanno trovato e come correggerlo**.

Analogia: immagina di assumere un fabbro per controllare se la tua casa è sicura. Il fabbro prova le serrature e le finestre, **con il tuo permesso e in un giorno concordato**, poi ti consegna un elenco di cosa va rinforzato. Se invece prova le serrature di un vicino senza permesso, non è un controllo: è un reato.

## 1.2 Pentest, scansione e altre verifiche

- **Valutazione delle vulnerabilità** (*vulnerability assessment*): un elenco, per lo più automatico, delle debolezze note. È ampia ma poco profonda.
- **Penetration test**: combina strumenti automatici e ragionamento umano per capire quali debolezze contano davvero e come si combinano. È più profondo ma più costoso.
- **Red team**: simula un avversario realistico per testare anche le capacità di rilevamento e risposta dell'organizzazione, di solito senza avvisare chi difende.
- **Audit e revisione del codice**: controllano configurazioni, processi o sorgenti rispetto a standard e buone pratiche.
- **Bug bounty**: programmi in cui un'organizzazione invita chiunque a segnalare vulnerabilità secondo regole pubblicate, con eventuali ricompense.

## 1.3 Tipi di test

- **Per prospettiva**: *black box* (il tester non conosce nulla del sistema), *grey box* (conosce qualcosa, per esempio un account di prova), *white box* (conosce documentazione e sorgenti).
- **Per oggetto**: rete esterna, rete interna, applicazioni web, API, applicazioni mobili, reti wireless, cloud, persone (test di *social engineering* concordati), sicurezza fisica.

## 1.4 Perché si fa

- verificare **prima** che qualcuno lo faccia con cattive intenzioni;

- rispettare requisiti di legge e standard (per esempio PCI DSS o NIS2 richiedono verifiche periodiche in molti contesti);
- dare priorità agli investimenti in sicurezza, mostrando i rischi reali;
- verificare che le difese e il monitoraggio funzionino.

## 1.5 I limiti

Un pentest è una **fotografia** in un momento e con un ambito preciso: non dimostra che un sistema è sicuro, dimostra solo cosa è stato trovato in quel tempo. Per questo si ripete e si affianca ad altre pratiche (capitolo 10 del Libro 5).

## 1.6 Il confine legale

In Italia l'accesso abusivo a un sistema informatico è un reato (art. 615-ter del codice penale), e leggi analoghe esistono in quasi tutti i paesi. Un'intenzione buona non cambia la situazione: ciò che rende legale un test è **l'autorizzazione scritta di chi ha il potere di darla**. Questo vale per tutto il resto del libro.

## 1.7 Esercizio pratico

Esercizio di lettura e riflessione, senza strumenti.

1. Cerca e leggi il testo dell'articolo 615-ter del codice penale italiano e di un sommario del Computer Misuse Act (Regno Unito) o del CFAA (Stati Uniti). Annota in due righe la differenza tra "accesso autorizzato" e "accesso abusivo".
2. Su un foglio, per ciascuna situazione scrivi "lecito" o "illecito" e perché: (a) provare un programma vulnerabile sulla tua macchina virtuale; (b) scansionare il sito del tuo comune per curiosità; (c) testare il sito di un cliente con contratto firmato e ambito definito; (d) provare la password dell'amico sul suo account "per dimostrargli che è debole".

## Verifica del capitolo

1. Cos'è un penetration test, in una frase?
2. Qual è la differenza tra valutazione delle vulnerabilità e pentest?
3. Cosa distingue black box, grey box e white box?
4. Perché un pentest non dimostra che un sistema è sicuro?
5. Cosa rende legale un test di sicurezza?

# Capitolo 2: Ambito, regole d'ingaggio e

**contratti**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai quali documenti servono prima di un test e cosa devono contenere: ambito, regole d'ingaggio, autorizzazione e riservatezza.

## 2.1 Prima di tutto, i documenti

Il lavoro vero di un pentest inizia **prima** di toccare qualsiasi sistema. I documenti principali:

- **Accordo di servizio** (contratto): chi fa cosa, tempi, costi, responsabilità.
- **NDA** (accordo di riservatezza): i dati che il tester vede restano riservati.
- **Autorizzazione scritta** firmata da chi ha davvero il potere di concederla. Attenzione ai sistemi di terze parti (provider cloud, fornitori, hosting): il cliente non può autorizzare il test di sistemi che non sono suoi, e molti provider hanno proprie politiche.
- **Rules of Engagement** (regole d'ingaggio): le regole operative del test.

## 2.2 L'ambito (scope)

L'ambito dice **cosa si può testare**: indirizzi, domini, applicazioni, ambienti. E, altrettanto importante, **cosa è escluso**. Regola semplice: **tutto ciò che non è esplicitamente nell'ambito è fuori**. Se durante il test emerge un sistema interessante non elencato, il tester si ferma e chiede, non procede.

## 2.3 Le regole d'ingaggio

Definiscono, per esempio:

- le **date e le fasce orarie** in cui si può testare;
- le **tecniche vietate** (per esempio attacchi che bloccano i servizi, o test sulle persone);
- gli **indirizzi di provenienza** dei test, così che il cliente riconosca il traffico;
- i **contatti di emergenza** e come si ferma il test in caso di problemi;
- la gestione dei **dati sensibili** trovati;
- cosa fare se si scopre una **vulnerabilità grave** o un compromesso già in corso (si avvisa subito).

## 2.4 Il principio del minimo impatto

Un tester professionista non vuole danneggiare niente. Si evitano azioni che possono interrompere servizi di produzione, si preferiscono ambienti di prova, si fanno backup dove serve e si dimostra un problema con la prova **più piccola** che basti, senza prelevare dati reali che non servono.

## 2.5 Esercizio pratico

Redigi un **modello di scheda d'ambito** per un incarico fittizio (un sito di e-commerce di un amico, che ti ha dato il consenso). Crea un file `scheda_ambito.txt` nella cartella `~/laboratorio` con le sezioni:

```
 CLIENTE:
 REFERENTE E CONTATTO DI EMERGENZA:
 OBIETTIVO DEL TEST:
 SISTEMI IN AMBITO:
 SISTEMI ESCLUSI:
 TECNICHE VIETATE:
 DATE E ORARI:
 INDIRIZZO DI PROVENIENZA DEI TEST:
 GESTIONE DEI DATI SENSIBILI:
 FIRMA DI CHI AUTORIZZA E DATA:
```

Compila ogni voce con valori inventati. Poi scrivi tre righe su cosa succederebbe se mancasse la voce "SISTEMI ESCLUSI".

## Verifica del capitolo

1. Cosa deve contenere la scheda d'ambito?
2. Perché il cliente non può autorizzare il test di sistemi altrui?
3. Cosa fa un tester quando scopre un sistema non elencato nell'ambito?
4. Cosa sono le regole d'ingaggio?
5. Cosa significa "minimo impatto"?

# Capitolo 3: Il metodo e le fasi

## Obiettivo del capitolo

Alla fine di questo capitolo conoscerai le fasi standard di un pentest, gli standard di riferimento e come si ragiona in modo ordinato invece che a tentativi.

## 3.1 Perché serve un metodo

Un test improvvisato lascia buchi e non è ripetibile. Gli standard riconosciuti danno uno schema comune:

- **PTES** (*Penetration Testing Execution Standard*): descrive le fasi di un incarico, dai preparativi al rapporto.
- **OWASP WSTG** (*Web Security Testing Guide*): guida dettagliata per testare applicazioni web.
- **NIST SP 800-115**: guida del NIST alla verifica tecnica di sicurezza.
- **MITRE ATT&CK**: catalogo delle tecniche usate dagli avversari reali, utile per descrivere cosa si è verificato e per dialogare con chi difende.

## 3.2 Le fasi

1. **Preparazione**: obiettivi, ambito, regole, contratti (capitolo 2).
2. **Raccolta di informazioni**: cosa è esposto e cosa fa il sistema.
3. **Modellazione delle minacce**: quali beni contano e cosa potrebbe andare storto (Libro 5, capitolo 2).
4. **Analisi delle vulnerabilità**: individuare le debolezze possibili.
5. **Verifica**: dimostrare, con la prova minima e controllata, che una debolezza è reale e quanto pesa.
6. **Post-verifica**: capire l'impatto, documentare, **ripulire** ciò che si è creato durante il test.
7. **Rapporto** e **restituzione**: scrivere, presentare, rispondere alle domande.
8. **Ritest**: dopo le correzioni, verificare che il problema sia risolto.

## 3.3 Ragionare, non solo eseguire

Un buon tester si pone domande: cosa fa questo sistema? Chi si fida di chi? Dove passano i dati? Cosa succede se un'ipotesi del progettista è sbagliata? Gli strumenti accelerano il lavoro, ma i difetti più importanti (di logica, di autorizzazione, di progetto) richiedono ragionamento.

## 3.4 Prendere appunti

Il rapporto finale nasce dagli appunti. Si registra **cosa**, **dove**, **quando**, **con quale strumento e parametri**, **cosa si è osservato**. Appunti ordinati permettono di ripetere una verifica e di difenderla davanti al cliente.

## 3.5 Esercizio pratico

Crea un **quaderno di laboratorio** in `~/laboratorio/appunti.md` con questo modello di voce, e compila due voci d'esempio sulle attività del Libro 5 (per esempio la scansione con ZAP della tua applicazione):

```
 DATA/ORA:
 OBIETTIVO:
 SISTEMA (e conferma che è mio o autorizzato):
 STRUMENTO E PARAMETRI:
 OSSERVAZIONE:
 PROVA (comando o schermata):
 CONCLUSIONE:
```

Poi scegli una fase del paragrafo 3.2 e scrivi due frasi su cosa potrebbe andare storto se la saltassi.

## Verifica del capitolo

1. Cosa sono PTES, OWASP WSTG e MITRE ATT&CK?
2. Quali sono le fasi di un pentest, in ordine?
3. Perché la fase di post-verifica include una pulizia?
4. Cosa si registra negli appunti?
5. Perché il ragionamento conta più degli strumenti per i difetti di logica?

# Capitolo 4: Raccolta di informazioni

## Obiettivo del capitolo

Alla fine di questo capitolo saprai distinguere raccolta passiva e attiva, quali informazioni si cercano e come usare strumenti semplici **solo sui tuoi sistemi o su quelli autorizzati**.

## 4.1 Che cosa si cerca

Prima di valutare qualcosa bisogna capire cosa c'è: domini e sottodomini, indirizzi, servizi in ascolto, tecnologie e versioni, persone e ruoli, informazioni pubblicate per errore. Nel Libro 3 hai visto lo stesso ragionamento come "superficie d'attacco".

## 4.2 Raccolta passiva e attiva

- **Passiva** (OSINT, *open source intelligence*): si usano fonti pubbliche senza interagire con il bersaglio: registri DNS pubblici, sito web, motori di ricerca, repository pubblici, offerte di lavoro (rivelano le tecnologie usate), certificati pubblici.
- **Attiva**: si interagisce con i sistemi (scansioni, richieste). Lascia tracce nei registri del bersaglio e **richiede autorizzazione**.

Anche la raccolta passiva ha regole: si lavora su ciò che riguarda l'ambito, si rispetta la privacy delle persone e non si raccolgono dati personali oltre a ciò che serve.

## 4.3 Scansione delle porte, in concetto

Una **scansione delle porte** chiede a un sistema quali porte rispondono (Libro 1 e 4). Il risultato dice quali servizi sono raggiungibili, e identificandone la versione si può confrontare con elenchi di vulnerabilità note (Libro 3, capitolo 8). Lo strumento più noto è **Nmap**, gratuito e documentato.

Una scansione non è mai "innocua" in assoluto: può generare allarmi o, su sistemi fragili, carico. Per questo si pianifica, si limita la velocità e si fa solo dove si è autorizzati.

## 4.4 Segnali da leggere

- servizi che non dovrebbero essere esposti (un database raggiungibile da Internet);
- versioni vecchie o non più supportate;
- pagine di amministrazione, ambienti di prova o file di backup raggiungibili;
- intestazioni e messaggi di errore che rivelano troppo (Libro 5, capitolo 8).

## 4.5 Esercizio pratico

Lavora **solo sulla tua macchina**. In Ubuntu (WSL2):

```
 sudo apt update
 sudo apt install -y nmap
```

Avvia l'applicazione Flask del Libro 5 (`flask --app app run`) in una finestra e, da un'altra, controlla cosa vede Nmap **sul tuo stesso computer**:

```
 nmap -p 1-10000 127.0.0.1
 nmap -sV -p 5000 127.0.0.1
```

Annota: quali porte sono aperte, quale servizio e quale versione viene riconosciuta sulla 5000. Poi ferma Flask e ripeti la prima scansione: cosa cambia? Infine, nel quaderno di laboratorio (capitolo 3), scrivi una voce per questa prova.

**Regola:** non puntare mai Nmap su indirizzi che non siano il tuo computer, la tua rete di prova o un sistema che ti ha autorizzato per iscritto.

Per la parte passiva, cerca il **tuo** dominio, se ne hai uno, o un dominio di prova, e consulta i registri DNS pubblici con `dig` (Libro 4) per vedere quali record sono visibili a chiunque.

## Verifica del capitolo

1. Qual è la differenza tra raccolta passiva e attiva?
2. Perché la raccolta attiva richiede autorizzazione?
3. Cosa ti dice una scansione delle porte?
4. Quali segnali, nei risultati, suggeriscono un'esposizione eccessiva?
5. Perché si limita la velocità di una scansione?

# Capitolo 5: Valutazione delle vulnerabilità

## Obiettivo del capitolo

Alla fine di questo capitolo saprai usare i cataloghi (CVE, CWE, CVSS), leggere i risultati di uno scanner senza prenderli alla lettera e riconoscere i falsi positivi.

## 5.1 Dai servizi alle vulnerabilità

Una volta identificati servizi e versioni, si cercano le vulnerabilità note che li riguardano. Le fonti principali:

- **CVE**: l'identificativo pubblico di una vulnerabilità (per esempio CVE-2021-44228).
- **NVD** (*National Vulnerability Database*): la banca dati del NIST con i dettagli.
- **CWE**: il catalogo dei **tipi** di debolezza (per esempio "iniezione SQL").
- **CVSS**: il sistema di punteggio della gravità, da 0 a 10.
- **EPSS** e l'elenco **CISA KEV** (*Known Exploited Vulnerabilities*): indicano quali vulnerabilità sono davvero sfruttate nella realtà, utili per decidere cosa correggere prima.

## 5.2 Gli scanner di vulnerabilità

Strumenti come **OpenVAS/Greenbone** (gratuito), Nessus o Nuclei confrontano ciò che trovano con basi di conoscenza. Sono utili ma **non sono verità**:

- **falsi positivi**: segnalano un problema che non esiste (per esempio basandosi su un numero di versione che il sistema ha già corretto con una patch);
- **falsi negativi**: non vedono problemi reali, soprattutto di logica o di autorizzazione;
- possono generare **carico** o allarmi.

Per questo ogni risultato va **verificato e contestualizzato** prima di finire in un rapporto.

## 5.3 La gravità non è il rischio

Il punteggio CVSS misura la gravità tecnica in astratto. Il **rischio** dipende anche da: il sistema è raggiungibile da fuori? contiene dati importanti? esistono difese che riducono l'impatto? la vulnerabilità è già sfruttata? Una vulnerabilità "critica" su un sistema isolato e senza dati può contare meno di una "media" su un portale pubblico con dati dei clienti.

## 5.4 Dare la priorità

Un ordine ragionevole: prima ciò che è **esposto a Internet**, **sfruttato nella realtà** (KEV), con **impatto alto** sui beni importanti, e **facile da correggere**. Il resto si pianifica.

## 5.5 Esercizio pratico

**Parte 1: leggere un CVE.** Cerca nella NVD un CVE famoso a tua scelta (per esempio quello di Log4Shell, CVE-2021-44228). Annota: descrizione, punteggio CVSS e il **vettore** (che cosa significano accesso da rete, complessità, privilegi richiesti, interazione dell'utente), CWE associata, versioni interessate, correzione indicata. Controlla se compare nell'elenco CISA KEV.

**Parte 2: analisi del tuo laboratorio.** Nella cartella `~/laboratorio`, con l'ambiente Python attivo, ripeti `pip-audit` (Libro 5, capitolo 9). Per ogni vulnerabilità trovata, se ce ne sono, compila nel quaderno: CVE, gravità, la tua applicazione è davvero esposta? quale correzione esiste?

**Parte 3: priorità.** Ordina queste tre situazioni dalla più urgente alla meno urgente e motiva: (a) vulnerabilità critica su un server interno senza dati e senza accesso dall'esterno; (b) vulnerabilità media nel login di un portale pubblico con dati dei clienti, già sfruttata; (c) vulnerabilità bassa in una pagina di prova scollegata.

## Verifica del capitolo

1. Cosa sono CVE, CWE e CVSS?
2. Cos'è un falso positivo e perché succede?
3. Perché gravità e rischio non sono la stessa cosa?
4. A cosa serve l'elenco CISA KEV?
5. Che criteri usi per dare la priorità alle correzioni?

# Capitolo 6: Laboratori legali e pratica

**guidata**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai preparare un laboratorio sicuro e isolato e conoscerai le piattaforme legali dove esercitarti, con regole chiare su come usarle.

## 6.1 Perché un laboratorio

Le competenze di sicurezza si imparano facendo, ma farlo su sistemi altrui è illegale. La soluzione è costruire il proprio **laboratorio**, o usare piattaforme che mettono a disposizione bersagli apposta, con regole di partecipazione esplicite.

## 6.2 Il tuo laboratorio

- una **macchina virtuale** (VirtualBox o WSL2 con Ubuntu, come nei libri precedenti) come ambiente di lavoro;
- applicazioni volutamente vulnerabili avviate **solo in locale** (Libro 5, capitolo 10);
- **rete isolata**: la VM deve usare una rete solo interna oppure NAT, **mai** collegata direttamente alla rete di casa con servizi vulnerabili in ascolto;
- **istantanee** (*snapshot*) prima di ogni esperimento, per tornare indietro;
- un **quaderno** per gli appunti (capitolo 3).

## 6.3 Applicazioni create per essere attaccate

- **OWASP Juice Shop**, **DVWA**, **WebGoat**: applicazioni web didattiche.
- **PortSwigger Web Security Academy**: lezioni e laboratori online gratuiti per il web.
- **Metasploitable** e simili: macchine virtuali intenzionalmente vulnerabili. Vanno tenute **solo su rete isolata**, perché sono davvero insicure.
- **VulnHub**: archivio di macchine virtuali da scaricare, con difficoltà diverse.

## 6.4 Piattaforme online

- **TryHackMe**: percorsi guidati e stanze spiegate passo passo, adatte a chi parte da zero.
- **Hack The Box** e **HTB Academy**: più impegnative.
- **OverTheWire**: giochi per imparare la riga di comando e i concetti di base.
- **CTF** (*Capture The Flag*): gare con sfide a punti, spesso con archivi delle edizioni passate.

Le offerte gratuite e a pagamento cambiano nel tempo: controlla sempre cosa è incluso. Leggi **le regole della piattaforma**: valgono solo i bersagli messi a disposizione e nessun altro.

## 6.5 Imparare bene da una guida

Quando segui una stanza guidata:

1. leggi l'obiettivo e **prova a ragionare** prima di guardare l'aiuto;
2. dopo aver risolto, chiediti **perché funzionava** e come lo si sarebbe impedito: è la parte che ti serve nel mondo reale;
3. scrivi nel quaderno cosa hai imparato, anche gli errori;
4. approfondisci il concetto con le risorse OWASP o la documentazione.

## 6.6 Esercizio pratico

1. Controlla le impostazioni di rete della tua VM e assicurati che sia NAT o rete interna. Crea uno snapshot chiamato "pulita".
2. Iscriviti a **TryHackMe** (o piattaforma equivalente) e completa la prima stanza introduttiva del percorso per principianti.
3. Nel quaderno di laboratorio scrivi: cosa hai imparato, cosa non ti era chiaro, una domanda che vuoi approfondire.
4. Imposta un obiettivo realistico: per esempio due stanze a settimana per il prossimo mese.

## Verifica del capitolo

1. Perché non si prova ciò che si impara su sistemi altrui?
2. Perché le macchine vulnerabili vanno su una rete isolata?
3. A cosa servono gli snapshot?
4. Cosa chiedi a te stesso dopo aver risolto una sfida guidata?
5. Cosa devi sempre leggere prima di usare una piattaforma?

# Capitolo 7: Applicazioni web, reti e identità

**nel pentest**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa si verifica tipicamente in ciascun tipo di incarico, collegando ciò che hai imparato nei libri precedenti alla pratica professionale, e come si ragiona sulle debolezze di progetto.

## 7.1 Applicazioni web e API

Il riferimento è la OWASP WSTG, che segue le stesse categorie del Libro 5: autenticazione, sessioni, controllo degli accessi, validazione degli input, configurazione, logica applicativa. Nei test web i difetti più importanti sono spesso di **autorizzazione e di logica**, perché gli scanner li vedono poco. Un esempio di domanda che si pone un tester: "se due utenti hanno ruoli diversi, posso verificare che ciascuno veda solo i propri oggetti?", ossia lo stesso controllo del Libro 5, capitolo 7, ma applicato a tutta l'applicazione, con account di prova forniti dal cliente.

## 7.2 Reti esterne e interne

- **Rete esterna**: cosa è raggiungibile da Internet, servizi esposti inutilmente, versioni vecchie, configurazioni deboli di accesso remoto.
- **Rete interna**: cosa succede se qualcuno entra (un portatile compromesso, un ospite): la rete è **segmentata** (Libro 3)? le credenziali sono protette? i servizi interni sono aggiornati?

Un tema ricorrente: i problemi di **configurazione e di gestione** (password predefinite, condivisioni aperte, mancanza di segmentazione, privilegi eccessivi) pesano più di molte vulnerabilità sofisticate.

## 7.3 Identità e Active Directory

In molte aziende l'identità degli utenti è gestita da un servizio centrale, spesso **Active Directory** o un equivalente cloud. I test sull'identità verificano, a livello di configurazione e di processo: politica delle password e MFA, account con privilegi eccessivi, account di servizio mal protetti, separazione tra amministratori e utenti. I miglioramenti tipici sono difensivi: privilegio minimo, MFA, livelli di amministrazione separati, monitoraggio degli eventi di autenticazione.

## 7.4 Il fattore umano

Phishing e altre tecniche di **social engineering** si testano solo se sono nell'ambito, con regole etiche precise: obiettivo educativo, nessun danno alle persone, nessuna raccolta di dati personali non necessaria, nessuna umiliazione di singoli. Il risultato è utile per la formazione dell'organizzazione, non per colpevolizzare.

## 7.5 Cloud

Nel cloud le responsabilità sono condivise tra provider e cliente. I problemi più comuni sono di **configurazione**: archivi pubblici per errore, permessi troppo ampi, chiavi esposte, registrazione degli eventi spenta. I provider pubblicano le loro regole sui test di sicurezza: vanno lette prima.

## 7.6 Esercizio pratico

Crea nel quaderno una **lista di domande di verifica** (non comandi) per un'applicazione web con login e due ruoli. Per ciascuna categoria sotto indica tre domande a cui un tester deve rispondere, e il collegamento al capitolo del Libro 5 che spiega la difesa corrispondente:

- autenticazione e sessioni;
- controllo degli accessi;
- configurazione e intestazioni;
- gestione degli errori e dei log.

Esempio: "Un utente con ruolo base può leggere i dati di un altro utente cambiando l'identificativo nell'indirizzo? (Libro 5, cap. 7)".

## Verifica del capitolo

1. Perché i difetti di autorizzazione sono spesso sfuggiti agli scanner?
2. Cosa si verifica in un test di rete interna?
3. Cosa significa segmentazione e perché conta?
4. Quali regole etiche valgono per i test di social engineering?
5. Cosa sono i problemi di configurazione tipici del cloud?

# Capitolo 8: Il rapporto

## Obiettivo del capitolo

Alla fine di questo capitolo saprai scrivere un rapporto utile: chiaro per i dirigenti, preciso per i tecnici, con prove, gravità e raccomandazioni.

## 8.1 Il rapporto è il prodotto

Il cliente non compra le tue scansioni: compra la **comprensione** e un piano per migliorare. Un rapporto confuso rende inutile un test eccellente. Per questo è la competenza più sottovalutata e più importante di un pentester.

## 8.2 La struttura

1. **Sintesi per la direzione** (una pagina): cosa è stato testato, esito generale, i rischi principali in linguaggio non tecnico, cosa fare per prima.
2. **Ambito e metodo**: sistemi, date, standard seguiti, limiti del test.
3. **Riepilogo dei risultati**: tabella con gravità e stato.
4. **Dettaglio dei risultati**, uno per uno.
5. **Raccomandazioni** e piano di correzione con priorità.
6. **Appendici**: elenco degli strumenti, dati di supporto.

## 8.3 Come si descrive un risultato

Ogni risultato ha, di solito:

- **titolo** chiaro;
- **gravità** (con motivazione, per esempio CVSS e contesto);
- **dove** (sistema o funzione);
- **descrizione**: cos'è e perché conta, con linguaggio comprensibile;
- **prove**: schermate o richieste/risposte **ripulite dai dati sensibili**, sufficienti a riprodurre l'osservazione, ma non un manuale per abusarne;
- **impatto** concreto per l'organizzazione;
- **rimedio**: cosa fare, con riferimenti (OWASP, CWE, documentazione del produttore);
- **riferimenti** utili.

## 8.4 Scrivere bene

- usa frasi brevi e termini coerenti;
- separa **fatti** (cosa hai osservato) da **opinioni** (cosa pensi che significhi);

- non esagerare la gravità e non nascondere i limiti: la credibilità è tutto;
- evita il tono di accusa: il rapporto è per migliorare, non per giudicare;
- tratta le informazioni del cliente come riservate, anche dopo la fine dell'incarico.

## 8.5 La restituzione

Dopo il rapporto si presenta il risultato al cliente, spiegando le priorità e rispondendo alle domande. Poi, dopo le correzioni, si fa il **ritest** per verificare che i problemi siano risolti.

## 8.6 Esercizio pratico

Scrivi un **mini-rapporto** su un risultato del tuo laboratorio, per esempio quello trovato da ZAP nel Libro 5 o da `pip-audit` (Libro 5, capitolo 9). Crea `rapporto_prova.md` con:

```
 TITOLO:
 GRAVITA' E MOTIVAZIONE:
 DOVE:
 DESCRIZIONE (in 3 frasi, comprensibile a un non tecnico):
 PROVA (schermata o output, ripulito):
 IMPATTO:
 RIMEDIO:
 RIFERIMENTI:
```

Poi scrivi una **sintesi per la direzione** di cinque righe. Rileggila e chiediti: un dirigente capirebbe cosa fare per primo?

## Verifica del capitolo

1. Perché il rapporto è la parte più importante del lavoro?
2. Cosa contiene la sintesi per la direzione?
3. Quali elementi ha la descrizione di un risultato?
4. Perché le prove vanno ripulite dai dati sensibili?
5. A cosa serve il ritest?

# Capitolo 9: Etica, legge e professionalità

## Obiettivo del capitolo

Alla fine di questo capitolo saprai quali principi etici e quali obblighi legali guidano il lavoro, come si gestiscono le segnalazioni di vulnerabilità e cosa significa comportarsi da professionista.

## 9.1 I principi

- **Autorizzazione prima di tutto**: nessuna eccezione.
- **Non nuocere**: minimo impatto, nessuna distruzione di dati, nessuna interruzione non concordata.
- **Riservatezza**: ciò che vedi resta del cliente.
- **Onestà**: riporti ciò che hai trovato, anche se è imbarazzante, e i limiti di ciò che non hai potuto verificare.
- **Competenza**: non prometti ciò che non sai fare e non lavori fuori dal tuo livello senza supporto.
- **Rispetto per le persone**: dati personali raccolti solo se necessari, protetti e cancellati a fine incarico secondo il contratto.

## 9.2 Aspetti legali in breve

Le norme variano da paese a paese e non sono consulenza legale. In Italia sono rilevanti il reato di accesso abusivo a un sistema informatico, le norme sulla protezione dei dati personali (GDPR) e quelle sul trattamento dei dati dei lavoratori. Il cliente e il tester si tutelano con **contratto, ambito scritto e autorizzazione formale**. In caso di dubbi serve un professionista legale.

## 9.3 Divulgazione responsabile

Se trovi una vulnerabilità **per caso**, su un sistema che non hai attaccato:

1. **fermati**: non esplorare, non scaricare dati, non provare "solo un'altra cosa";
2. cerca la **politica di divulgazione** dell'organizzazione (spesso `/.well-known/security.txt`);
3. scrivi una segnalazione **breve e fattuale**: dove, cosa hai osservato, come contattarti, senza dettagli per abusarne;
4. dai all'organizzazione un tempo ragionevole per correggere prima di parlarne in pubblico;
5. conserva copia di ciò che hai inviato.

I **bug bounty** formalizzano questo processo con regole scritte (cosa è in ambito, cosa è vietato, come segnalare). Prima di partecipare, leggile con attenzione: fuori da quelle regole non sei protetto.

## 9.4 Lavorare bene a lungo

Un incarico fatto bene è fatto di piccole abitudini: appunti ordinati, dati dei clienti su dischi cifrati, strumenti aggiornati, ambienti di prova separati da quelli di lavoro, cancellazione sicura dei dati a fine incarico secondo il contratto, e formazione continua.

## 9.5 Esercizio pratico

Scrivi nel quaderno un tuo **codice di condotta personale** di dieci righe, con le regole che ti impegni a rispettare. Poi analizza questi due casi e rispondi per iscritto:

1. Studi un sito per curiosità e noti per caso che una pagina mostra dati di altri utenti. Cosa fai, in ordine?
2. Un amico ti chiede di "provare" a entrare nell'account del suo ex. Cosa rispondi e perché?

Cerca infine la politica di divulgazione (`security.txt`) di tre siti noti e annota cosa chiedono ai ricercatori.

## Verifica del capitolo

1. Quali sono i principi etici fondamentali del lavoro?
2. Cosa fai se trovi per caso una vulnerabilità?
3. Cos'è la divulgazione responsabile?
4. Perché le regole di un bug bounty vanno lette con attenzione?
5. Quali buone abitudini proteggono i dati dei clienti?

# Capitolo 10: Carriera e prossimi passi

## Obiettivo del capitolo

Alla fine di questo capitolo conoscerai i ruoli, le competenze, le certificazioni e il percorso realistico per lavorare nel penetration testing, e come costruire il tuo portfolio in modo etico.

## 10.1 Ruoli

- **Penetration tester / ethical hacker**: esegue i test e scrive i rapporti.
- **Red teamer**: simula avversari in incarichi più lunghi e complessi.
- **Application security engineer**: lavora con gli sviluppatori per rendere sicure le applicazioni.
- **Consulente di sicurezza**: affianca i clienti su valutazione e miglioramento.
- **Ruoli difensivi** (analista SOC, rilevamento e risposta): spesso un ottimo punto di partenza, perché insegnano come appaiono gli attacchi dal lato di chi difende (Libro 7).

## 10.2 Competenze

Reti, Linux e Windows, programmazione (almeno Python e un po' di Bash), sicurezza web, capacità di lettura e di scrittura, curiosità e pazienza. La scrittura del rapporto conta quanto la parte tecnica.

## 10.3 Certificazioni

Alcune sono riconosciute dal mercato, tra cui **CompTIA Security+** (base), **eJPT** (pratica per principianti), **PNPT**, **OSCP** (molto apprezzata, molto pratica), **GPEN**, e certificazioni web come **BSCP** (PortSwigger). Prezzi e contenuti cambiano: controlla i siti ufficiali. Le certificazioni aiutano, ma non sostituiscono la pratica dimostrabile.

## 10.4 Il portfolio etico

- un **blog** con *write-up* (resoconti) delle stanze e dei laboratori che hai risolto, spiegando il ragionamento e la difesa, senza violare le regole della piattaforma, che spesso vietano di pubblicare le soluzioni di sfide attive;
- **progetti** su GitHub: strumenti difensivi, script di analisi, applicazioni sicure;
- partecipazione a **CTF** e a comunità di sicurezza;
- segnalazioni in **bug bounty** con regole chiare, quando ti senti pronto;
- contributi a progetti open source di sicurezza.

## 10.5 Un percorso realistico

1. consolida le basi (Libri 1-5);

2. continua con pratica guidata costante (capitolo 6);
3. specializzati in un'area, per esempio web;
4. ottieni una o due certificazioni mirate;
5. cerca ruoli di ingresso, anche difensivi, e crescita dall'interno;
6. continua a studiare: il campo cambia di continuo.

## 10.6 Esercizio pratico

Scrivi un **piano a dodici mesi**, con obiettivi trimestrali: cosa studiare, cosa praticare, cosa pubblicare nel tuo portfolio, quale certificazione valutare. Poi trova tre annunci di lavoro per ruoli di ingresso in sicurezza e annota le competenze che chiedono. Confrontale con ciò che già sai: il tuo "elenco delle lacune" è il programma dei prossimi mesi.

## Verifica del capitolo

1. Quali ruoli esistono nel campo del penetration testing e della sicurezza offensiva?
2. Perché un ruolo difensivo può essere un buon punto di partenza?
3. Cosa dovresti sempre controllare prima di scegliere una certificazione?
4. Cosa non devi pubblicare nel tuo blog di sfide?
5. Quali sono i passi di un percorso realistico?

## Conclusione del Libro 6

Hai visto cos'è un penetration test e perché si fa solo con autorizzazione, come si definiscono ambito e regole, il metodo e le fasi, la raccolta di informazioni, la valutazione delle vulnerabilità, i laboratori legali dove esercitarti, la scrittura del rapporto, l'etica e la carriera. La parte tecnica di dettaglio la costruirai nei laboratori guidati, con metodo e con le regole di questo libro.

Il passo successivo è il Libro 7, **Difesa e monitoraggio (SOC)**: come si osservano i sistemi, si leggono i log, si rilevano e si gestiscono gli incidenti. Chi capisce la difesa diventa anche un miglior tester.
