# Capitolo 1: Come funziona un'applicazione

**web**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come è fatta un'applicazione web, quali sono le parti che la compongono, perché ogni dato che arriva dal browser va considerato non fidato, e avrai un piccolo ambiente di laboratorio locale per gli esercizi del libro.

## 1.1 Dal Libro 4 al Libro 5

Nel Libro 4 hai imparato a leggere il traffico di rete, compreso HTTP. Ora sali di livello: guardi **cosa c'è dietro** quelle richieste, cioè l'applicazione che le riceve, le elabora e risponde. La maggior parte dei servizi che usi ogni giorno (banca, posta, negozi online, social) è un'applicazione web.

L'approccio di questo libro è **difensivo**: capire come nascono le vulnerabilità per saperle riconoscere e, soprattutto, prevenirle. Non troverai elenchi di trucchi per attaccare siti. Troverai le cause degli errori, i modi di correggerli e laboratori legali dove esercitarti.

## 1.2 Le parti di un'applicazione web

Un'applicazione web ha tre componenti principali:

- il **client** (il browser): mostra le pagine ed esegue il codice JavaScript sul tuo computer;
- il **server** (il backend): riceve le richieste, applica la logica dell'applicazione, controlla chi sei e cosa puoi fare;
- il **database**: conserva i dati, come utenti, ordini e messaggi.

Spesso ci sono anche **API**, servizi che il client chiama per ottenere o inviare dati, di solito in formato JSON, e componenti esterni come librerie, servizi di pagamento e sistemi di autenticazione.

## 1.3 Il principio più importante: il client non è fidato

Tutto ciò che il browser invia al server può essere **modificato da chi lo usa**: i campi dei moduli, i parametri nell'indirizzo, le intestazioni, i cookie, perfino i controlli fatti da JavaScript. Chi usa gli strumenti del browser, o un proxy, può cambiare qualunque cosa prima che parta.

Da qui discende la regola d'oro della sicurezza web: **il server deve verificare tutto**. Un controllo fatto solo nel browser (per esempio "il campo non può essere vuoto" o "il pulsante Amministrazione è nascosto") è utile per l'utente, ma **non è un controllo di sicurezza**.

Un confine in cui i dati passano da una parte non fidata a una fidata si chiama **confine di fiducia** (trust boundary). Ogni volta che un dato lo attraversa, va validato e trattato con cautela.

## 1.4 Anatomia di un indirizzo (URL)

```
 https://www.esempio.it:443/negozio/prodotti?categoria=libri&pagina=2#recensioni
```

- **https**: lo schema, cioè il protocollo;
- **www.esempio.it**: l'host;
- **:443**: la porta (spesso omessa, perché è quella predefinita);
- **/negozio/prodotti**: il percorso della risorsa;
- **?categoria=libri&pagina=2**: la query, cioè i parametri;
- **#recensioni**: il frammento, che resta nel browser e non viene inviato al server.

I parametri nell'indirizzo sono **input dell'utente** come qualsiasi altro, anche se sembrano parte del sito.

## 1.5 Cookie e sessioni

HTTP non ricorda nulla: ogni richiesta è indipendente. Per sapere che sei sempre la stessa persona dopo il login, il server ti assegna un **identificativo di sessione**, che il browser rimanda a ogni richiesta, di solito in un **cookie**. Chi ottiene quell'identificativo può spacciarsi per te. Per questo i cookie di sessione vanno protetti con attributi appositi, che vedrai nel capitolo 6.

## 1.6 La same-origin policy

I browser applicano una regola di sicurezza fondamentale, la **same-origin policy**: uno script caricato da un sito non può leggere i dati di un altro sito. Un'**origine** è la combinazione di schema, host e porta. È ciò che impedisce a una pagina qualsiasi di leggere la tua posta aperta in un'altra scheda. Molti attacchi web cercano di aggirarla o di sfruttare i suoi limiti.

## 1.7 Esercizio pratico

**Parte 1: osservare una richiesta reale.** Apri il browser su un sito qualsiasi e premi **F12** per aprire gli strumenti per sviluppatori. Nella scheda **Rete** (Network) ricarica la pagina e seleziona la prima richiesta. Annota:

1. il metodo e il codice di stato;
2. tre intestazioni della richiesta (per esempio `Host`, `User-Agent`, `Cookie`);
3. tre intestazioni della risposta.

Nella scheda **Applicazione** (o Archiviazione) apri la sezione dei cookie e guarda quali cookie ha impostato il sito.

**Parte 2: preparare il laboratorio.** In Ubuntu crea un ambiente Python isolato e installa Flask, un piccolo framework per applicazioni web:

```
 sudo apt install python3-venv python3-pip
 cd ~/laboratorio
 python3 -m venv venv
 source venv/bin/activate
 pip install flask
```

Quando l'ambiente è attivo, il prompt inizia con `(venv)`. Per uscire digita `deactivate`; per rientrare, esegui di nuovo `source venv/bin/activate` dalla cartella `~/laboratorio`.

Crea il file `app.py` con `nano app.py` e scrivi:

```
 from flask import Flask, request
 from markupsafe import escape
```

```
 app = Flask(__name__)
```

```
 @app.route("/")
 def home():
     nome = request.args.get("nome", "mondo")
     return "Ciao, " + str(escape(nome))
```

Avvia l'applicazione, che ascolta solo sul tuo computer, e provala da un'altra finestra di Ubuntu:

```
 flask --app app run
 curl -i "http://127.0.0.1:5000/?nome=Mario"
```

Osserva la risposta completa con `-i`: il codice di stato, le intestazioni che Flask aggiunge e il contenuto. Annota quali intestazioni di sicurezza **mancano**: ci tornerai nel capitolo 8. Ferma Flask con **Ctrl+C**.

## Verifica del capitolo

1. Quali sono le tre componenti principali di un'applicazione web?
2. Perché un controllo fatto solo in JavaScript non è un controllo di sicurezza?
3. Cos'è un confine di fiducia?
4. A cosa serve un identificativo di sessione?
5. Cosa impone la same-origin policy?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 2.

# Capitolo 2: OWASP Top 10 e modello di

**minaccia**

## Obiettivo del capitolo

Alla fine di questo capitolo conoscerai le dieci categorie di rischio dell'OWASP Top 10:2025, saprai cosa rappresentano e dove le affronterai in questo libro, e saprai usare un metodo semplice per ragionare sulle minacce di un'applicazione.

## 2.1 Cos'è OWASP

**OWASP** (Open Worldwide Application Security Project) è una comunità senza scopo di lucro che produce risorse gratuite sulla sicurezza delle applicazioni. La più famosa è la **OWASP Top 10**, un elenco dei rischi più critici per le applicazioni web, aggiornato ogni pochi anni. L'edizione più recente è la **Top 10:2025**, pubblicata nel novembre 2025.

Una precisazione importante: la Top 10 è un **documento di consapevolezza**, non una lista di controllo completa né uno standard di conformità. Serve a capire dove stanno i problemi più diffusi. Per un controllo approfondito esistono altri documenti OWASP, come l'**ASVS** (Application Security Verification Standard) e le **Cheat Sheet**, guide pratiche per ogni argomento.

## 2.2 Le dieci categorie del 2025

- **A01 - Broken Access Control** (controllo degli accessi non funzionante): gli utenti riescono a fare o vedere cose che non dovrebbero. È al primo posto. Nel 2025 include anche l'SSRF. Capitolo 7.
- **A02 - Security Misconfiguration** (errori di configurazione): impostazioni predefinite, servizi inutili, messaggi di errore troppo dettagliati, intestazioni mancanti. Capitolo 8.
- **A03 - Software Supply Chain Failures** (compromissioni della catena di fornitura): librerie, dipendenze e strumenti di sviluppo vulnerabili o manomessi. Categoria nuova nella sua forma ampliata. Capitolo 9.
- **A04 - Cryptographic Failures** (errori di crittografia): dati sensibili non protetti, algoritmi deboli, chiavi gestite male. Capitolo 8.
- **A05 - Injection**: dati dell'utente interpretati come comandi, dalle query al database ai comandi del sistema, fino allo scripting tra siti (XSS). Capitoli 4 e 5.
- **A06 - Insecure Design** (progettazione insicura): errori che nascono prima del codice, nelle scelte di progetto. Capitolo 10.
- **A07 - Authentication Failures** (errori di autenticazione): login, password e sessioni gestiti male. Capitolo 6.
- **A08 - Software or Data Integrity Failures** (errori di integrità): aggiornamenti, codice e dati accettati senza verificarne l'origine. Capitolo 9.

- **A09 - Security Logging & Alerting Failures** (log e allarmi): non registrare gli eventi importanti, o non agire quando accadono. Capitolo 9.
- **A10 - Mishandling of Exceptional Conditions** (gestione errata delle condizioni eccezionali): errori gestiti male, applicazioni che in caso di problema "falliscono aperte". Categoria nuova. Capitolo 9.

Nota come il tema ricorrente sia sempre lo stesso: **dati non fidati**, **permessi non verificati** e **configurazioni trascurate**.

## 2.3 Pensare come un difensore: il modello di minaccia

Prima di scrivere il codice, o prima di proteggerlo, conviene chiedersi: cosa può andare storto? Il **modello di minaccia** (threat modeling) è un esercizio semplice, che si può fare con carta e penna, con quattro domande:

1. **Cosa stiamo costruendo?** Disegna le parti dell'applicazione e il percorso dei dati.
2. **Cosa può andare storto?** Elenca le minacce.
3. **Cosa facciamo per ridurle?** Scegli i controlli.
4. **Abbiamo fatto un buon lavoro?** Verifica e rivedi.

Per la seconda domanda è utile lo schema **STRIDE**, che ricorda sei categorie di minaccia:

- **S**poofing: fingersi qualcun altro;
- **T**ampering: modificare dati o codice;
- **R**epudiation: negare di aver compiuto un'azione, se non esistono tracce;
- **I**nformation disclosure: far trapelare informazioni;
- **D**enial of service: rendere il servizio indisponibile;
- **E**levation of privilege: ottenere più permessi di quelli dovuti.

Ritrovi il filo con il Libro 3: STRIDE è un altro modo di guardare riservatezza, integrità e disponibilità.

## 2.4 La superficie d'attacco di un'applicazione web

Ogni punto in cui l'applicazione riceve dati dall'esterno è un possibile ingresso:

- i **moduli** e i campi di ricerca;
- i **parametri** negli indirizzi;
- le **intestazioni** e i **cookie**;
- il **caricamento di file**;
- le **API** e i servizi collegati;
- le **pagine di amministrazione** e di recupero della password;

- le **dipendenze** esterne e gli strumenti di sviluppo.

Elencare i punti d'ingresso è già un passo di difesa: non si può proteggere ciò che non si conosce.

## 2.5 Esercizio pratico

Prendi un'applicazione web immaginaria, per esempio un piccolo negozio online con registrazione, carrello, pagamento e una pagina di amministrazione. Su un foglio fai tre cose:

1. **Disegna** le parti: browser, server, database e un servizio di pagamento esterno. Segna i confini di fiducia.
2. **Elenca** almeno otto punti d'ingresso dei dati.
3. **Compila** una tabella con tre colonne: una minaccia, la categoria STRIDE, la categoria OWASP Top 10 più vicina. Scrivine almeno cinque. Per esempio: "un utente guarda gli ordini di un altro" è information disclosure e rientra in A01.

Poi apri il sito top10.owasp.org/2025 (esiste anche la traduzione in italiano) e leggi la pagina di **A01**. Annota le prime tre misure di prevenzione che consiglia.

## Verifica del capitolo

1. Cos'è la OWASP Top 10, e perché non è una lista di controllo completa?
2. Quale categoria è al primo posto nel 2025?
3. Cosa significa A05 - Injection?
4. Cosa rappresentano le lettere di STRIDE? Citane tre.
5. Perché elencare i punti d'ingresso è già una forma di difesa?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 3.

# Capitolo 3: Strumenti e regole del gioco

## Obiettivo del capitolo

Alla fine di questo capitolo saprai quali strumenti servono per studiare la sicurezza di un'applicazione web, come funziona un proxy di analisi, e quali regole di autorizzazione devi rispettare sempre. Prepari il tuo laboratorio.

## 3.1 Le regole prima degli strumenti

Gli strumenti di questo capitolo possono osservare e analizzare un'applicazione web in modo approfondito. Per questo valgono regole ferme, come per la cattura del traffico nel Libro 4:

- usali **solo su applicazioni tue**, su laboratori didattici creati apposta, o su sistemi per i quali hai un'**autorizzazione scritta** che definisce che cosa puoi fare (lo *scope*);
- non testare siti altrui "per curiosità": anche una scansione automatica può causare disservizi e può essere considerata un tentativo di intrusione;
- non usare dati reali di altre persone;
- se trovi per caso una vulnerabilità in un sito che non è tuo, non sfruttarla: segnalala in modo responsabile, secondo quanto visto nel capitolo 10 del Libro 3.

## 3.2 Gli strumenti del browser

Gli **strumenti per sviluppatori** (tasto **F12**) sono il primo laboratorio che hai già a disposizione. Le schede più utili sono:

- **Rete**: tutte le richieste e risposte, con intestazioni e contenuto;
- **Elementi**: la struttura della pagina (HTML) com'è nel browser;
- **Console**: messaggi di errore e di sicurezza, come quelli di una politica di sicurezza dei contenuti che blocca qualcosa;
- **Applicazione**: cookie e archiviazione locale.

## 3.3 curl: le richieste a mano

Con `curl` puoi inviare richieste HTTP dal terminale e vedere esattamente ciò che torna. Le opzioni che userai di più:

- `curl -i URL`: mostra intestazioni e contenuto;
- `curl -I URL`: mostra solo le intestazioni;
- `curl -v URL`: mostra anche i dettagli della connessione;
- `curl -H "Nome: valore" URL`: aggiunge un'intestazione;
- `curl -X POST -d "campo=valore" URL`: invia dati con il metodo POST;
- `curl -c cookie.txt -b cookie.txt URL`: salva e riutilizza i cookie.

## 3.4 Il proxy di analisi

Un **proxy di analisi** si mette **tra il tuo browser e il server**: ogni richiesta e risposta passa da lui, e tu puoi guardarla, fermarla e modificarla prima che prosegua. Gli strumenti più noti sono **ZAP** (Zed Attack Proxy, gratuito e open source) e **Burp Suite**, di cui esiste una versione Community gratuita.

Il proxy è, per costruzione, un "man-in-the-middle" (capitolo 4 del Libro 4). Per leggere anche il traffico HTTPS, il browser deve fidarsi di un **certificato del proxy**, che quindi installi tu nel browser di prova. Due regole di igiene: usa un **profilo del browser separato** per i test, e **rimuovi il certificato** quando hai finito, per non lasciare il tuo browser esposto a un'autorità non necessaria.

Le funzioni principali di un proxy di analisi sono:

- **registrare** tutto ciò che passa, creando una mappa del sito;
- **intercettare** e modificare richieste e risposte, per verificare come reagisce l'applicazione a dati inattesi;
- **scansione passiva**: analizza il traffico che passa, senza inviare nulla di nuovo, e segnala problemi come intestazioni mancanti o cookie non protetti;
- **scansione attiva**: invia richieste di prova all'applicazione per cercare vulnerabilità. È **invasiva**: usala solo su bersagli autorizzati, mai su siti altrui.

## 3.5 Altri strumenti utili

- **Wireshark** e `tcpdump` (Libro 4): per il traffico di rete. Con HTTPS non vedi il contenuto, ma i metadati.
- **Un editor di codice** e un ambiente locale come quello creato nel capitolo 1.
- **Strumenti di analisi del codice** e delle dipendenze, che vedrai nei capitoli 9 e 10.

## 3.6 Esercizio pratico

Installa ZAP in Windows scaricandolo dal sito ufficiale, zaproxy.org. Poi:

1. In Ubuntu, nella cartella `~/laboratorio` con l'ambiente attivo, avvia la tua applicazione del capitolo 1 con `flask --app app run`.
2. Avvia ZAP e scegli **Automated Scan** (o **Quick Start**). Come URL del bersaglio inserisci `http://localhost:5000`. Se non risponde, usa l'indirizzo IP di Ubuntu, che trovi con `hostname -I`, seguito da `:5000`.
3. Quando la scansione termina, apri la scheda degli **Avvisi** (Alerts).

**Attenzione:** questo bersaglio è **tuo**, un'applicazione di prova sul tuo computer. Non inserire mai l'indirizzo di un sito altrui.

Annota per iscritto: quanti avvisi ha trovato ZAP? Quali sono i due di gravità più alta? Scegli un avviso, per esempio quello sull'intestazione mancante contro il clickjacking, e leggi la descrizione e la soluzione proposta. Nel capitolo 8 li correggerai.

Quando hai finito, ferma Flask con **Ctrl+C**.

## Verifica del capitolo

1. In quali casi puoi usare uno strumento di analisi su un'applicazione web?
2. A cosa serve un proxy di analisi?
3. Qual è la differenza tra scansione passiva e scansione attiva?
4. Perché usare un profilo del browser separato per i test?
5. Cosa fa l'opzione `-I` di curl?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 4.

# Capitolo 4: Injection, il problema dei dati

**scambiati per comandi**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare cos'è l'injection, perché nasce, come si previene con le query parametrizzate e con l'uso sicuro dei comandi di sistema, e perché la validazione dell'input da sola non basta.

## 4.1 Il problema di fondo

Molti linguaggi di programmazione e molti sistemi ricevono **istruzioni sotto forma di testo**: le query SQL per il database, i comandi della shell, le query di ricerca, i modelli delle pagine. L'**injection** nasce quando un'applicazione costruisce uno di questi testi **mescolando le istruzioni con i dati dell'utente**, in modo che il sistema non riesca più a distinguere i due.

Un'analogia: immagina un modulo di richiesta che dice "Il sottoscritto ______ chiede un rimborso". Se qualcuno scrive nel campo del nome una frase che cambia il significato dell'intera richiesta, e l'impiegato la esegue come se fosse un'istruzione, il problema non è il modulo: è che il sistema ha trattato un **dato** come un **ordine**.

L'injection è nella categoria **A05** della Top 10:2025, e comprende SQL injection, command injection, injection nei modelli (template), e anche il cross-site scripting, che vedremo nel capitolo 5.

## 4.2 L'SQL injection, in breve

Un'applicazione spesso interroga un database in questo modo: "cerca l'utente con questo nome". Se il programmatore costruisce la query **unendo come testo** il nome ricevuto dall'utente, qualunque carattere speciale presente nel nome può **cambiare la struttura** della query.

Il risultato, a seconda dei casi, può essere:

- **lettura di dati** che non dovrebbero essere accessibili;
- **modifica o cancellazione** di dati;
- **aggiramento dell'autenticazione**;
- in certi ambienti, **esecuzione di comandi** sul server.

È una delle vulnerabilità più antiche e più dannose. Esiste una difesa efficace e semplice, che funziona ogni volta se usata sempre.

## 4.3 La difesa principale: query parametrizzate

Con una **query parametrizzata** (o *prepared statement*) l'applicazione invia al database **separatamente** il testo della query, con dei segnaposto, e i **valori** da inserire. Il database sa che i valori sono **solo dati**: qualunque carattere contengano, non potranno mai diventare istruzioni.

La differenza si vede nel codice. L'approccio **da evitare**, con i dati incollati nel testo:

```
 query = "SELECT id, nome FROM utenti WHERE nome = '" + nome + "'"
```

L'approccio **corretto**, con un segnaposto e il valore passato a parte:

```
 query = "SELECT id, nome FROM utenti WHERE nome = ?"
 conn.execute(query, (nome,))
```

Le stesse regole valgono se usi un **ORM**, uno strumento che costruisce le query per te: usalo con i suoi metodi standard e **non incollare mai testo** nelle sue parti di query grezza.

## 4.4 Le altre difese

Le query parametrizzate sono la difesa principale, ma non l'unica. Si affiancano:

- **Validazione dell'input**: controlla che i dati abbiano il formato atteso (un numero sia un numero, un codice abbia la lunghezza giusta). Meglio una **lista di valori ammessi** (allowlist) che un elenco di caratteri vietati, perché è impossibile prevedere tutti i trucchi. La validazione è un aiuto, **non sostituisce** le query parametrizzate.
- **Minimo privilegio**: l'account con cui l'applicazione si collega al database deve avere solo i permessi che servono. Se non può cancellare tabelle o leggere dati di altre applicazioni, il danno di un errore si limita.
- **Messaggi di errore generici**: non mostrare all'utente l'errore del database, che rivela struttura e dettagli (capitolo 8).
- **Strumenti di controllo**: i **WAF** (Web Application Firewall) filtrano le richieste sospette, ma sono un livello aggiuntivo, non una scusa per scrivere codice debole.

## 4.5 Command injection

Lo stesso problema esiste per i **comandi del sistema operativo**. Se l'applicazione costruisce una riga di comando unendo del testo ricevuto dall'utente e la passa alla shell, i caratteri speciali della shell possono aggiungere altri comandi.

Le regole sono:

- **evita** di chiamare la shell quando esiste una funzione del linguaggio che fa lo stesso lavoro;
- se devi eseguire un programma, passa il comando e gli argomenti come **elenco separato**, senza passare dalla shell;

- **valida** l'input con un formato rigido, per esempio verificando che sia davvero un indirizzo IP.

In Python, l'approccio sicuro è `subprocess.run` con una **lista** di argomenti, e senza `shell=True`.

## 4.6 Esercizio pratico

Con l'ambiente Python del capitolo 1 attivo, crea il file `db_demo.py` con `nano`:

```
 import sqlite3
```

```
 conn = sqlite3.connect(":memory:")
 conn.execute("CREATE TABLE utenti (id INTEGER PRIMARY KEY, nome TEXT)")
 conn.execute("INSERT INTO utenti (nome) VALUES (?)", ("Mario",))
 conn.execute("INSERT INTO utenti (nome) VALUES (?)", ("Paola",))
```

```
 def cerca_sbagliato(nome):
     q = "SELECT id, nome FROM utenti WHERE nome = '" + nome + "'"
     return conn.execute(q).fetchall()
```

```
 def cerca_corretto(nome):
     q = "SELECT id, nome FROM utenti WHERE nome = ?"
     return conn.execute(q, (nome,)).fetchall()
```

```
 for n in ["Mario", "D'Angelo"]:
     for f in (cerca_sbagliato, cerca_corretto):
         try:
             print(f.__name__, n, f(n))
         except Exception as e:
             print(f.__name__, n, "ERRORE:", e)
```

Eseguilo con `python3 db_demo.py`. Osserva il risultato per il nome **D'Angelo**, un cognome normalissimo con un apostrofo. La versione sbagliata va in errore: non per un attacco, ma perché ha mescolato dati e istruzioni. Se un semplice apostrofo la rompe, un utente con cattive intenzioni può usare lo stesso difetto in modo molto più dannoso. La versione con il segnaposto funziona sempre.

Poi prova la validazione dell'input per un comando di sistema. Crea `ping_demo.py`:

```
 import ipaddress
 import subprocess
```

```
 def ping(host):
     ip = ipaddress.ip_address(host)   # errore se non e' un IP valido
     r = subprocess.run(["ping", "-c", "1", str(ip)],
                        capture_output=True, text=True)
     return r.returncode
```

```
 for valore in ["127.0.0.1", "pippo"]:
     try:
         print(valore, "->", ping(valore))
     except ValueError:
         print(valore, "-> rifiutato: non e' un indirizzo IP")
```

Eseguilo. Il primo valore viene accettato, il secondo rifiutato **prima** di arrivare al sistema. Annota: quali due difese del paragrafo 4.5 sono state applicate in questo codice?

## Verifica del capitolo

1. Cosa significa che un'applicazione tratta un dato come un comando?
2. Cos'è una query parametrizzata e perché è la difesa principale contro l'SQL injection?
3. Perché la sola validazione dell'input non basta?
4. Perché è utile il principio del minimo privilegio sull'account del database?
5. Come si esegue un programma esterno in modo più sicuro da Python?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 5.

# Capitolo 5: XSS e output encoding

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è il cross-site scripting (XSS), quali tipi esistono, perché le difese principali sono la codifica dell'output e un uso corretto dei modelli, e come le politiche di sicurezza dei contenuti ne riducono i danni.

## 5.1 Cos'è l'XSS

Il **cross-site scripting** (XSS) è una forma di injection in cui l'applicazione inserisce nelle pagine **testo ricevuto da un utente** senza codificarlo, e il browser lo interpreta come **HTML o JavaScript**. Il codice eseguito appartiene alla pagina del sito legittimo, quindi ha i suoi stessi diritti nel browser della vittima.

Cosa può causare:

- usare la sessione della vittima per compiere azioni a suo nome;
- leggere dati visibili nella pagina;
- rubare cookie di sessione non protetti;
- modificare ciò che l'utente vede, per esempio mostrando falsi moduli di accesso.

L'XSS è molto frequente, ma di solito con impatto minore dell'SQL injection: è per questo che nella Top 10 è citato come "alta frequenza, basso impatto" nel gruppo A05.

## 5.2 I tre tipi

- **XSS riflesso**: il testo arriva in una richiesta (per esempio in un parametro) e torna subito nella risposta. La vittima deve essere indotta a seguire un link costruito ad arte.
- **XSS memorizzato** (stored): il testo viene salvato dall'applicazione, per esempio in un commento o in un profilo, e mostrato a **tutti** gli utenti che visitano quella pagina. È il più pericoloso.
- **XSS basato sul DOM**: l'errore sta nel JavaScript del browser, che prende dati da una fonte non fidata (come l'indirizzo) e li inserisce nella pagina in modo non sicuro.

## 5.3 La difesa principale: codificare l'output

Il principio è lo stesso dell'injection: **separare dati e codice**. Prima di inserire un testo in una pagina, lo si **codifica** per il contesto in cui finirà, così il browser lo mostra come testo e non lo esegue. Per esempio, il carattere `<` diventa `<`.

Il contesto conta: serve una codifica diversa per il contenuto HTML, per gli attributi, per il JavaScript e per gli indirizzi. Per questo non conviene farlo a mano.

Le regole pratiche:

- usa **motori di modelli** (template) con la **codifica automatica attiva**: Jinja2 (in Flask), Django, React e quasi tutti i framework moderni lo fanno per impostazione predefinita;
- diffida di tutte le funzioni che dicono di **disattivare** la protezione: in Jinja2 il filtro `safe`, in React `dangerouslySetInnerHTML`, in JavaScript `innerHTML`. Il nome stesso è un avvertimento;
- in JavaScript preferisci `textContent`, che inserisce testo e non HTML;
- se devi accettare HTML dall'utente (un editor di testo, per esempio), **ripulisci** il contenuto con una libreria apposita e mantenuta, come DOMPurify o bleach, non con filtri scritti da te.

## 5.4 Le difese aggiuntive

- **Content Security Policy** (CSP): un'intestazione con cui il server dice al browser da dove possono provenire gli script e le altre risorse. Una CSP restrittiva, che vieta gli script inseriti nella pagina e permette solo quelli del tuo sito, **riduce molto i danni** anche se un XSS sfugge.
- **Cookie**`HttpOnly`: il cookie non è leggibile da JavaScript, quindi un XSS non può rubare la sessione in quel modo (capitolo 6).
- **Validazione dell'input**: utile, ma non sostituisce la codifica dell'output.

## 5.5 Esercizio pratico

Crea nella cartella `~/laboratorio` il file `xss_demo.py`:

```
 from flask import Flask, request, render_template_string
```

```
 app = Flask(__name__)
```

```
 MODELLO = "<p>Hai scritto: {{ testo }}</p>"
```

```
 @app.route("/commento")
 def commento():
     testo = request.args.get("t", "")
     return render_template_string(MODELLO, testo=testo)
```

Avvia l'applicazione con `flask --app xss_demo run`. Da un'altra finestra, invia un testo che contiene del semplice HTML per il grassetto:

```
 curl -G --data-urlencode "t=<b>ciao</b>" \
   http://127.0.0.1:5000/commento
```

Osserva la risposta: i simboli `<` e `>` sono stati trasformati in `<` e `>`, quindi il browser mostrerebbe i caratteri come testo invece di applicare il grassetto. È la **codifica automatica** di Jinja2.

Ora ferma Flask, modifica il modello aggiungendo il filtro `safe`:

```
 MODELLO = "<p>Hai scritto: {{ testo|safe }}</p>"
```

Riavvia e ripeti la richiesta. Questa volta l'HTML passa **così com'è**: il browser interpreterebbe il testo del visitatore come markup. Qui hai usato un innocuo grassetto, ma lo stesso difetto permetterebbe l'esecuzione di codice. Annota: perché `safe` va usato solo su contenuti che l'applicazione ha prodotto o ripulito da sola?

Ripristina il modello originale. Infine apri nel browser un sito qualsiasi e, dagli strumenti per sviluppatori, guarda nella scheda **Rete** se tra le intestazioni di risposta compare `Content-Security-Policy`. Annota se il sito la usa.

## Verifica del capitolo

1. Cosa causa un XSS?
2. Qual è la differenza tra XSS riflesso e memorizzato?
3. Perché la codifica dell'output è la difesa principale?
4. Cosa fa una Content Security Policy?
5. Perché il filtro `safe` di Jinja2 va usato con grande cautela?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 6.

# Capitolo 6: Autenticazione e sessioni

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come si progetta un login sicuro: come conservare le password, come difendersi da tentativi ripetuti, come funzionano le sessioni e i cookie, e quali attributi li proteggono. Questo capitolo corrisponde alla categoria **A07 - Authentication Failures**.

## 6.1 Autenticare è più difficile di quanto sembri

L'**autenticazione** risponde alla domanda "chi sei?". L'**autorizzazione** (capitolo 7) risponde a "cosa puoi fare?". Nel Libro 3 hai visto password, hash, salt e MFA come concetti. Qui li applichi a un'applicazione vera.

La regola d'oro: **non costruire da zero** ciò che esiste già ben fatto. Framework e librerie mature (o servizi di identità come OpenID Connect) gestiscono login, sessioni e recupero della password meglio di codice scritto in fretta. Il tuo compito è usarli bene.

## 6.2 Conservare le password

Come visto nel Libro 3, un'applicazione non conserva mai la password, ma il suo **hash con salt**, calcolato con un algoritmo **lento e progettato per le password**: Argon2, scrypt o bcrypt. Mai MD5, SHA-1 o un semplice SHA-256 senza salt e senza costo di calcolo.

Il codice giusto è sempre quello della libreria del framework: genera il salt da solo, sceglie parametri ragionevoli e confronta in modo sicuro. Non inventare formule.

## 6.3 La politica delle password

Le raccomandazioni moderne (per esempio quelle del NIST) sono diverse dalle vecchie abitudini:

- **lunghezza** prima della complessità: accetta passphrase lunghe, anche con spazi;
- **niente scadenza obbligatoria** a intervalli fissi, che spinge a scegliere password prevedibili; cambiala quando c'è un sospetto di violazione;
- **controlla le password note**: rifiuta quelle che compaiono in elenchi di password già violate o troppo comuni;
- **consenti il copia-incolla** e i gestori di password;
- **offri l'MFA**, preferibilmente con app o chiavi fisiche.

## 6.4 Difendersi dai tentativi ripetuti

Un login esposto riceve di continuo tentativi automatici: provare molte password su un account (*brute force*) o provare coppie di credenziali già rubate altrove (*credential stuffing*). Le difese:

- **limitare la velocità** dei tentativi per account e per indirizzo, con attese crescenti;

- **blocchi temporanei** invece di blocchi definitivi, che permetterebbero a chiunque di bloccare gli account altrui;
- **MFA**, la difesa più efficace anche contro password rubate;
- **avvisi** all'utente per accessi insoliti;
- **messaggi uniformi**: "credenziali non valide", senza dire se è sbagliato il nome utente o la password, altrimenti si aiuta chi cerca account esistenti.

## 6.5 Il recupero della password

Il modulo "password dimenticata" è un punto debole classico, perché aggira il login. Regole:

- il **link di reimpostazione** contiene un codice **casuale, lungo, monouso e a scadenza breve**;
- la risposta alla richiesta è **uguale** sia che l'indirizzo esista, sia che non esista;
- dopo il cambio si **invalidano le sessioni** aperte e si avvisa l'utente;
- niente "domande segrete" con risposte facili da trovare (il cognome da nubile della madre, la città natale).

## 6.6 Le sessioni

Dopo il login il server crea una **sessione** e dà al browser un identificativo (capitolo 1), di solito in un cookie. Chi ruba quell'identificativo è, per il server, l'utente. Le regole per le sessioni:

- identificativo **casuale e lungo**, generato dal framework;
- **nuovo identificativo dopo il login**, per evitare che un identificativo scelto da altri diventi valido (*session fixation*);
- **scadenza** per inattività e scadenza assoluta;
- **logout** che invalida la sessione **sul server**, non solo nel browser;
- l'identificativo non deve comparire negli indirizzi.

## 6.7 Gli attributi dei cookie

Il cookie di sessione si protegge con tre attributi:

- **Secure**: il cookie viaggia solo su HTTPS;
- **HttpOnly**: il codice JavaScript della pagina non può leggerlo, quindi un XSS (capitolo 5) non può rubarlo direttamente;
- **SameSite** (`Lax` o `Strict`): il browser non lo invia nelle richieste che partono da altri siti, e questo riduce il rischio di CSRF (capitolo 7).

Si aggiungono, quando serve, `Path`, `Domain` ed `Expires` o `Max-Age`.

## 6.8 Una nota sui token JWT

Molte API usano **JWT** (JSON Web Token): un token firmato con le informazioni dell'utente. Sono comodi ma si usano male facilmente. Regole minime: verifica **sempre la firma** con un algoritmo stabilito dal server, imposta una **scadenza breve**, non metterci dati sensibili (il contenuto è leggibile, la firma garantisce solo che non sia stato modificato) e tieni segreta la chiave. Un token rubato resta valido fino alla scadenza, quindi prevedi come revocarlo.

## 6.9 Esercizio pratico

**Parte 1: l'hash di una password.** Con l'ambiente Python attivo, crea `hash_demo.py`:

```
 from werkzeug.security import generate_password_hash
 from werkzeug.security import check_password_hash
```

```
 p = "la-mia-passphrase-di-prova"
 h1 = generate_password_hash(p)
 h2 = generate_password_hash(p)
```

```
 print(h1)
 print(h2)
 print("Uguali?", h1 == h2)
 print("Verifica corretta:", check_password_hash(h1, p))
 print("Verifica errata:", check_password_hash(h1, "sbagliata"))
```

Eseguilo con `python3 hash_demo.py`. Rispondi: perché le due stringhe sono diverse, pur partendo dalla stessa password? Cosa ti dice il prefisso dell'hash sull'algoritmo usato?

**Parte 2: gli attributi del cookie.** Crea `cookie_demo.py`:

```
 from flask import Flask, make_response
```

```
 app = Flask(__name__)
```

```
 @app.route("/accedi")
 def accedi():
     risposta = make_response("Sessione di prova creata")
     risposta.set_cookie(
         "sessione", "valore-di-prova",
         httponly=True, secure=True, samesite="Lax",
     )
     return risposta
```

Avvia con `flask --app cookie_demo run` e, da un'altra finestra, osserva l'intestazione `Set-Cookie`:

```
 curl -i http://127.0.0.1:5000/accedi
```

Annota gli attributi che compaiono. Poi rimuovi uno alla volta `httponly`, `secure` e `samesite`, riavvia e verifica come cambia la riga.

**Parte 3: un sito reale.** Nel browser, accedi a un tuo account, apri gli strumenti per sviluppatori, scheda **Applicazione**, sezione dei cookie. Per il cookie di sessione, controlla se ha le caselle `HttpOnly` e `Secure` attive. Non copiare né condividere mai il valore del cookie: equivale alla tua password mentre la sessione è valida.

## Verifica del capitolo

1. Perché non si usa un semplice SHA-256 per conservare le password?
2. Perché il messaggio di errore del login deve essere uguale per nome utente e password sbagliati?
3. Quali sono le caratteristiche di un buon link di reimpostazione della password?
4. A cosa servono gli attributi `Secure`, `HttpOnly` e `SameSite`?
5. Perché il logout deve invalidare la sessione sul server?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 7.

# Capitolo 7: Controllo degli accessi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare perché il controllo degli accessi è il rischio numero uno secondo la OWASP Top 10:2025, riconoscere i difetti più comuni (accesso a oggetti altrui, funzioni riservate non protette, CSRF, SSRF) e applicare le difese di base.

## 7.1 Il rischio al primo posto

Il **controllo degli accessi** (*access control*) stabilisce cosa può fare ogni utente autenticato. Quando non funziona, un utente riesce a vedere o modificare dati altrui, o a usare funzioni riservate. Nella Top 10:2025 è **A01 - Broken Access Control**, al primo posto, e nel 2025 include anche l'SSRF.

Perché è così frequente? Perché non lo risolve un framework in automatico: ogni **singola richiesta** deve essere controllata dal programmatore, e basta dimenticarne una.

## 7.2 I principi

- **Nega per impostazione predefinita**: se una regola non dice espressamente che puoi, non puoi.
- **Controlla sul server**, a ogni richiesta. Nascondere un pulsante nell'interfaccia non protegge la funzione (capitolo 1).
- **Minimo privilegio**: ognuno ha solo i diritti che gli servono (Libro 2 e 3).
- **Un solo punto di controllo**: centralizza le regole di autorizzazione, invece di ripeterle a mano in ogni funzione.
- **Registra i rifiuti**: i tentativi di accesso negato sono un segnale prezioso (capitolo 9).

## 7.3 I difetti più comuni

- **Accesso diretto a oggetti altrui (IDOR / BOLA)**: l'applicazione usa un identificativo nell'indirizzo, come `/documento/17`, e restituisce l'oggetto **senza controllare che appartenga a chi lo chiede**. Se l'utente cambia il numero, vede i documenti degli altri. Nelle API si chiama BOLA (*Broken Object Level Authorization*) ed è il problema più diffuso.
- **Escalation orizzontale e verticale**: la prima ti fa agire come un altro utente dello stesso livello, la seconda ti dà privilegi più alti (da utente ad amministratore).
- **Funzioni riservate raggiungibili**: una pagina o un'API di amministrazione non è linkata nell'interfaccia, ma risponde a chi ne conosce l'indirizzo (*forced browsing*). Nascondere non è proteggere.
- **Attraversamento dei percorsi** (*path traversal*): l'applicazione costruisce il nome di un file usando un valore dell'utente e permette di uscire dalla cartella prevista. Difesa: usare le funzioni sicure del framework per servire i file, e non unire percorsi a mano.

- **Modifica di campi non previsti** (*mass assignment*): l'applicazione accetta tutti i campi che l'utente invia e aggiorna anche quelli che non dovrebbe, come il ruolo. Difesa: elenco esplicito dei campi modificabili.

## 7.4 CSRF

Il **CSRF** (*Cross-Site Request Forgery*) sfrutta il fatto che il browser invia automaticamente i cookie. Se sei collegato al tuo sito di banca e visiti una pagina malevola, questa può far partire dal tuo browser una richiesta verso la banca, con il tuo cookie, senza che tu lo sappia.

Difese:

- cookie **SameSite** (`Lax` o `Strict`), come visto nel capitolo 6: oggi sono la protezione di base;
- **token anti-CSRF**: un valore casuale legato alla sessione, incluso nei moduli e verificato dal server;
- le azioni che **modificano dati** mai con il metodo GET, ma con POST, PUT o DELETE;
- verifica delle intestazioni `Origin` e `Referer` sulle richieste sensibili.

I framework più diffusi offrono la protezione CSRF già pronta: va attivata e non disattivata.

## 7.5 SSRF

Nella **SSRF** (*Server-Side Request Forgery*) l'applicazione riceve dall'utente un indirizzo e il **server stesso** lo visita (per esempio per scaricare un'immagine o un'anteprima). Un attaccante può farsi visitare dal server indirizzi **interni**, non raggiungibili da fuori: servizi di amministrazione, altri server della rete, o i servizi di metadati degli ambienti cloud, che possono contenere credenziali.

Difese:

- se possibile **non accettare indirizzi** dall'utente;
- usa una **lista di destinazioni ammesse** (allowlist) e verifica l'indirizzo **dopo** la risoluzione DNS;
- **blocca gli intervalli interni** (rete privata, loopback, indirizzi di metadati);
- limita in uscita ciò che il server può contattare, con regole di rete (Libro 3 e Libro 4);
- non restituire all'utente il contenuto grezzo della risposta.

Tutti questi sono concetti che hai già incontrato: segmentazione, firewall, minimo privilegio.

## 7.6 Esercizio pratico

Crea `acl_demo.py` con un controllo di appartenenza:

```
 from flask import Flask, request, abort
```

```
 app = Flask(__name__)
```

```
 DOCUMENTI = {
     1: {"proprietario": "mario", "titolo": "Contratto di Mario"},
     2: {"proprietario": "paola", "titolo": "Fattura di Paola"},
 }
```

```
 @app.route("/documento/<int:doc_id>")
 def documento(doc_id):
     # SOLO PER LA PROVA: in una vera app l'utente viene dalla sessione
     utente = request.headers.get("X-Utente", "")
     doc = DOCUMENTI.get(doc_id)
     if doc is None or doc["proprietario"] != utente:
         abort(404)
     return doc["titolo"]
```

Il controllo sull'utente avviene qui con un'intestazione **solo per semplicità didattica**: in un'applicazione vera l'identità viene dalla sessione, mai da un campo che il client può scrivere. Avvia con `flask --app acl_demo run` e prova:

```
 curl -i -H "X-Utente: mario" http://127.0.0.1:5000/documento/1
 curl -i -H "X-Utente: mario" http://127.0.0.1:5000/documento/2
 curl -i http://127.0.0.1:5000/documento/1
```

Annota il codice di stato di ciascuna risposta. Poi **elimina** per prova la condizione `doc["proprietario"] != utente`, riavvia e ripeti le richieste: vedrai come un solo controllo dimenticato espone i dati. Ripristina il codice. Rispondi: perché la risposta per un documento di un altro è `404` e non `403`?

**Parte di progetto:** disegna su un foglio una matrice dei permessi per un'applicazione con tre ruoli (visitatore, utente, amministratore) e cinque funzioni (leggere un articolo, scrivere un commento, modificare il proprio profilo, cancellare un commento altrui, vedere l'elenco degli utenti). Per ogni casella scrivi "sì" o "no". Quella matrice è il punto di partenza dei controlli.

## Verifica del capitolo

1. Cos'è un IDOR, e come si previene?
2. Perché nascondere un pulsante non protegge una funzione?
3. Come funziona un attacco CSRF, e quali sono due difese?
4. Cos'è la SSRF e perché può esporre risorse interne?
5. Cosa significa "nega per impostazione predefinita"?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 8.

# Capitolo 8: Configurazione, intestazioni e

**crittografia**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai riconoscere i problemi di configurazione più comuni, usare le intestazioni di sicurezza HTTP, impostare HTTPS in modo corretto e gestire i segreti. Corrisponde alle categorie **A02 - Security Misconfiguration** e **A04 - Cryptographic Failures**.

## 8.1 Il problema della configurazione

Un'applicazione perfetta nel codice può essere vulnerabile per come è configurata. Nel 2025 questa categoria è salita al secondo posto, perché sempre più comportamenti di un'applicazione dipendono da impostazioni, non dal codice. I problemi tipici:

- **credenziali e impostazioni predefinite** lasciate attive;
- **modalità di debug** attiva in produzione, che mostra errori dettagliati e a volte strumenti interattivi;
- **messaggi di errore** con percorsi, versioni o frammenti di query;
- **servizi, porte e pagine inutili** raggiungibili;
- **elenco dei file di una cartella** visibile (*directory listing*);
- **archivi cloud aperti** a tutti per errore;
- **permessi troppo ampi** sui file, sulle chiavi e sugli account;
- **software non aggiornato** (capitolo 9).

La regola è la solita del Libro 3: **hardening**. Rimuovi ciò che non serve, cambia i valori predefiniti, applica il minimo privilegio, confronta la configurazione con una lista di controllo.

## 8.2 Gli ambienti

Sviluppo, test e produzione devono essere **separati**: dati diversi, credenziali diverse, impostazioni diverse. Mai usare dati reali dei clienti in un ambiente di sviluppo e mai lasciare in produzione account di prova o strumenti di debug.

## 8.3 Le intestazioni di sicurezza HTTP

Il server può chiedere al browser di applicare protezioni aggiuntive con alcune intestazioni di risposta. Le principali:

- **Content-Security-Policy** (CSP): stabilisce da dove si possono caricare script, immagini e altre risorse. Riduce molto i danni di un XSS.

- **Strict-Transport-Security** (HSTS): obbliga il browser a usare sempre HTTPS per quel sito, per un periodo stabilito. Va inviata solo su connessioni HTTPS.
- **X-Content-Type-Options: nosniff**: impedisce al browser di "indovinare" il tipo di un file, che a volte permetteva di eseguire contenuti come script.
- **Protezione dal clickjacking**: l'intestazione `X-Frame-Options` o, in forma più moderna, `frame-ancestors` nella CSP, che impedisce di mostrare il tuo sito dentro un riquadro di un altro sito, dove l'utente potrebbe essere indotto a cliccare qualcosa senza accorgersene.
- **Referrer-Policy**: limita le informazioni sull'indirizzo di provenienza inviate ad altri siti.
- **Permissions-Policy**: disattiva funzioni del browser che non servono, come la fotocamera o la posizione.

Nessuna di queste sostituisce un codice corretto: sono **livelli aggiuntivi** (difesa in profondità).

## 8.4 CORS in breve

Per la same-origin policy (capitolo 1), una pagina non può leggere le risposte di un altro sito. Il **CORS** (*Cross-Origin Resource Sharing*) è il meccanismo con cui un server può **consentire** a certi siti di farlo. Un errore tipico è consentire **qualsiasi** origine, soprattutto insieme alle credenziali. Regola: elenca solo le origini che ti servono davvero.

## 8.5 HTTPS e crittografia

- **HTTPS ovunque**, anche per le pagine "senza dati sensibili", con reindirizzamento dalle richieste HTTP e con HSTS.
- **Versioni moderne di TLS** (1.2 e 1.3), senza protocolli obsoleti; **certificati** validi e rinnovati in automatico (per esempio con Let's Encrypt).
- **Cifra i dati sensibili a riposo** (archivi, backup, database) e proteggi le chiavi in un sistema dedicato, non accanto ai dati.
- **Non inventare algoritmi** e non usare quelli obsoleti: usa le librerie standard con le loro impostazioni raccomandate (Libro 3, capitolo 6).
- **Raccogli solo i dati che ti servono** e per il tempo che ti serve: un dato che non hai non può essere rubato.

## 8.6 Gestire i segreti

Password dei database, chiavi di API e chiavi di firma sono **segreti**. Gli errori più comuni sono scriverli nel codice e pubblicarli, per esempio su un repository, oppure inserirli in file di configurazione che finiscono nel controllo di versione. Regole:

- tienili in **variabili d'ambiente** o, meglio, in un **gestore di segreti**;
- aggiungi i file con i segreti a `.gitignore`;

- **ruota** subito qualsiasi segreto pubblicato per errore: cancellarlo dal repository non basta, perché resta nella cronologia e può essere già stato copiato;
- usa credenziali **diverse** per ogni ambiente e con permessi minimi.

## 8.7 Esercizio pratico

**Parte 1: osservare le intestazioni di un sito pubblico.** Leggere le intestazioni di una pagina pubblica equivale a visitarla. Esegui:

```
 curl -sI https://www.wikipedia.org | grep -iE \
   "strict-transport|content-security|x-content-type|x-frame|referrer"
```

Annota quali delle intestazioni del paragrafo 8.3 compaiono e quali no. Poi ripeti per un secondo sito che usi di frequente e confronta.

**Parte 2: proteggere la tua applicazione.** Crea `header_demo.py`:

```
 from flask import Flask
```

```
 app = Flask(__name__)
```

```
 @app.route("/")
 def home():
     return "Pagina di prova"
```

```
 @app.after_request
 def intestazioni(risposta):
     h = risposta.headers
     h["X-Content-Type-Options"] = "nosniff"
     h["X-Frame-Options"] = "DENY"
     h["Referrer-Policy"] = "no-referrer"
     h["Content-Security-Policy"] = "default-src 'self'"
     return risposta
```

Avvia con `flask --app header_demo run` e osserva:

```
 curl -I http://127.0.0.1:5000/
```

Confronta con la risposta della tua prima applicazione del capitolo 1 (`app.py`). Poi ripeti la scansione con ZAP del capitolo 3 sulla nuova applicazione: quali avvisi sono scomparsi? Nota che HSTS non è stata aggiunta: perché ha senso solo su HTTPS?

**Parte 3: cerca i segreti nei tuoi file.** Nella cartella `~/laboratorio` esegui:

```
 grep -rniE "(password|secret|api_?key|token)\s*=" \
   --include="*.py" --exclude-dir=venv .
```

Annota cosa trovi. Nei tuoi file di prova ci sono solo valori finti, ma abituati a farlo prima di pubblicare qualunque codice.

## Verifica del capitolo

1. Cosa causa un errore di configurazione, e perché è salito al secondo posto nella Top 10:2025?
2. Perché la modalità di debug non va mai attiva in produzione?
3. A cosa serve l'intestazione HSTS?
4. Perché un segreto pubblicato per errore va ruotato, e non solo cancellato?
5. Cos'è il CORS, e quale errore tipico va evitato?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 9.

# Capitolo 9: Dipendenze, API, errori e log

## Obiettivo del capitolo

Alla fine di questo capitolo saprai valutare i rischi che arrivano dal software di terzi, proteggere le API con regole di base, gestire gli errori senza far trapelare informazioni e registrare gli eventi di sicurezza. Corrisponde a **A03 - Software Supply Chain Failures**, **A08 - Software or Data Integrity Failures**, **A09 - Security Logging & Alerting Failures** e **A10 - Mishandling of Exceptional Conditions**.

## 9.1 Il software che non hai scritto

Un'applicazione moderna contiene molto più codice altrui che proprio: librerie, framework, immagini dei container, strumenti di compilazione. Ogni componente è una **dipendenza**, e ogni dipendenza può avere vulnerabilità (capitolo 8 del Libro 3) o essere compromessa. L'insieme di tutto ciò che entra nel tuo software, dal codice sorgente alla distribuzione, si chiama **catena di fornitura** (*supply chain*).

Nella Top 10:2025 questa categoria (A03) è salita al terzo posto, allargando il tema dai semplici componenti vecchi alla compromissione di tutto l'ecosistema. Gli OWASP stessi osservano che, pur essendo poco presente nei dati dei test, è tra quelle con impatto medio più alto.

## 9.2 I rischi principali

- **Componenti con vulnerabilità note**: la causa più comune, e la più evitabile.
- **Pacchetti dannosi con nome ingannevole** (*typosquatting*): un pacchetto con un nome quasi identico a quello famoso, pubblicato per ingannare chi sbaglia a digitare.
- **Pacchetti legittimi compromessi**: un autore perde il suo account, o un nuovo aggiornamento introduce codice malevolo.
- **Strumenti di sviluppo e di compilazione compromessi**: l'attacco avviene nella pipeline che produce il software.

## 9.3 Le difese

- **Sapere cosa usi**: tieni un elenco delle dipendenze con le versioni. Si chiama **SBOM** (*Software Bill of Materials*).
- **Fissare le versioni** con un file di blocco (`requirements.txt` con versioni precise, `package-lock.json`) per ottenere risultati ripetibili.
- **Controllare le vulnerabilità** con strumenti di analisi delle dipendenze: `pip-audit` per Python, `npm audit` per JavaScript, o servizi automatici come Dependabot.
- **Aggiornare con regolarità**, ma in modo controllato: leggi cosa cambia, prova prima.

- **Scegliere con attenzione**: preferisci pacchetti molto usati e mantenuti, controlla il nome esatto, evita dipendenze inutili.
- **Verificare l'integrità**: confronta le firme e gli hash quando sono disponibili.
- **Proteggere la pipeline**: pochi accessi, autenticazione a più fattori, segreti fuori dal codice.

## 9.4 Integrità del software e dei dati

La categoria **A08** riguarda il fidarsi di codice o dati **senza verificarne l'origine**: aggiornamenti scaricati senza controllare la firma, librerie caricate da fonti non verificate, dati serializzati ricevuti dall'esterno e ricostruiti senza controlli. Il caso più noto è la **deserializzazione non sicura**: alcuni formati (come `pickle` di Python) possono eseguire codice quando vengono caricati, quindi **non vanno mai usati su dati non fidati**. Per scambiare dati con l'esterno usa formati semplici come JSON, e valida lo schema.

## 9.5 Proteggere le API

Le API (capitolo 1) sono spesso il cuore delle applicazioni moderne, e spesso l'ingresso principale. Valgono le stesse regole del resto, con alcune attenzioni in più:

- **autenticazione** su ogni endpoint che non sia davvero pubblico;
- **autorizzazione a livello di oggetto e di funzione** (capitolo 7): controlla a chi appartiene ciò che viene richiesto;
- **limiti di frequenza** e di dimensione delle richieste, per evitare abusi e sovraccarichi;
- **validazione dello schema**: accetta solo i campi previsti, con i tipi e i limiti attesi;
- **risposte minime**: non restituire interi oggetti con campi interni se il client ne usa pochi;
- **versioni e documentazione** tenute sotto controllo: le vecchie versioni dimenticate sono un ingresso classico;
- **HTTPS** sempre e **messaggi di errore** uniformi.

OWASP mantiene una lista dedicata, la **OWASP API Security Top 10**, utile da leggere in parallelo.

## 9.6 Gestire gli errori (A10)

Gli errori sono inevitabili. Quello che conta è come si gestiscono. La nuova categoria A10 raccoglie problemi come:

- **errori non gestiti** che mostrano all'utente dettagli tecnici;
- **sistemi che "falliscono aperti"**: quando un controllo di sicurezza va in errore, l'applicazione permette l'accesso invece di negarlo;
- **stati inconsistenti** dopo un errore, per esempio un pagamento registrato a metà;
- **risorse non rilasciate**, che con un po' di carico portano a un blocco.

Regole: **fallisci in modo chiuso** (nega in caso di dubbio), gestisci gli errori in un **punto centrale**, mostra all'utente un messaggio **generico** e registra i **dettagli** solo nei log interni, e usa transazioni per le operazioni che devono avvenire tutte o nessuna.

## 9.7 Log e allarmi (A09)

Senza registri non si scopre un attacco, e senza allarmi i registri restano muti. Cosa **registrare**:

- accessi riusciti e **falliti**, cambi di password, uso dell'MFA;
- **accessi negati** e azioni di amministrazione;
- errori di validazione ripetuti e comportamenti anomali;
- con **data, ora, utente, indirizzo** e un identificativo della richiesta.

Cosa **non registrare**: password, token, numeri di carte, dati personali non necessari. E fai attenzione al contenuto dei messaggi: un testo inserito dall'utente può contenere a capo falsi che inquinano il registro, quindi si **ripulisce o limita** prima di scriverlo.

Poi servono gli **allarmi**: qualcuno o qualcosa deve accorgersi, per esempio, di cento login falliti in un minuto, e agire. Un buon registro senza nessuno che lo legga ha poco valore (Libro 3, capitolo 10, e il futuro libro sul monitoraggio).

## 9.8 Esercizio pratico

**Parte 1: controllare le dipendenze.** Con l'ambiente Python attivo:

```
 pip install pip-audit
 pip freeze > requirements.txt
 cat requirements.txt
 pip-audit
```

Annota quanti pacchetti ci sono nel file e se `pip-audit` segnala vulnerabilità. Se ne trova, leggi l'identificativo (CVE o simile) e la versione corretta, e prova ad aggiornare con `pip` `install --upgrade nome-pacchetto`. Se non ne trova, è un buon risultato: rifallo ogni tanto, perché ne vengono scoperte di nuove.

**Parte 2: errori e log.** Crea `log_demo.py`:

```
 import logging
 from flask import Flask, request
 from werkzeug.exceptions import HTTPException
```

```
 app = Flask(__name__)
 logging.basicConfig(level=logging.INFO)
```

```
 @app.route("/login", methods=["POST"])
 def login():
     utente = request.form.get("utente", "")[:30]
     app.logger.warning("login fallito utente=%r ip=%s",
                        utente, request.remote_addr)
     return "Credenziali non valide", 401
```

```
 @app.route("/guasto")
 def guasto():
     return str(1 / 0)
```

```
 @app.errorhandler(Exception)
 def errore_generico(e):
     if isinstance(e, HTTPException):
         return e
     app.logger.exception("errore non gestito")
     return "Si e' verificato un errore", 500
```

Avvia con `flask --app log_demo run`. Da un'altra finestra:

```
 curl -i -X POST -d "utente=mario&password=xyz" \
   http://127.0.0.1:5000/login
 curl -i http://127.0.0.1:5000/guasto
```

Poi guarda il terminale dove gira Flask. Rispondi: cosa vede l'utente nella risposta di `/guasto`? Cosa compare invece nel registro? La password inviata è stata scritta nel log? Perché è importante?

## Verifica del capitolo

1. Cos'è la catena di fornitura del software, e perché è un rischio?
2. Cos'è una SBOM?
3. Perché la deserializzazione di dati non fidati è pericolosa?
4. Cosa significa "fallire in modo chiuso"?
5. Quali informazioni non vanno mai scritte nei log?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 10.

# Capitolo 10: Sviluppo sicuro, test e

**laboratori**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai inserire la sicurezza fin dall'inizio del ciclo di sviluppo, usare strumenti di analisi del codice e dell'applicazione, e conoscerai laboratori legali per esercitarti. Chiude il Libro 5 e prepara il Libro 6. Corrisponde a **A06 - Insecure Design**.

## 10.1 La sicurezza non si aggiunge alla fine

**Insecure Design** significa che l'errore sta nel **progetto**, prima del codice: una funzione pensata male non si ripara con un'implementazione perfetta. Per esempio, un recupero della password che si basa su domande dal facile indovinare è difettoso **in sé**, anche se programmato bene.

La risposta è portare la sicurezza in **ogni fase** del ciclo di sviluppo (*Secure SDLC*, o "shift left", cioè spostare i controlli verso l'inizio):

1. **Requisiti**: scrivi requisiti di sicurezza, non solo funzionali ("il sistema blocca gli accessi dopo cinque tentativi falliti").
2. **Progettazione**: fai il modello di minaccia (capitolo 2), scegli schemi sicuri, pensa ai casi di abuso.
3. **Sviluppo**: usa le regole dei capitoli precedenti, framework affidabili, revisione del codice.
4. **Test**: prove automatiche e manuali.
5. **Rilascio**: configurazione sicura, segreti protetti.
6. **Gestione**: aggiornamenti, registri, risposta agli incidenti.

Un principio utile: i **valori predefiniti** devono essere sicuri. Chi non cambia nulla deve comunque essere protetto.

## 10.2 Risorse da avere sempre a portata di mano

- **OWASP Top 10:2025**: per capire i rischi principali.
- **OWASP Cheat Sheet Series**: guide brevi e pratiche, una per argomento (autenticazione, XSS, query, gestione delle sessioni, e così via).
- **OWASP ASVS**: un elenco di requisiti di verifica, per controlli più completi.
- **OWASP API Security Top 10**: per le API.
- **CWE** e **CVE**: i cataloghi delle debolezze e delle vulnerabilità (Libro 3).

## 10.3 Gli strumenti di test

- **SAST** (*Static Application Security Testing*): analizza il **codice sorgente** senza eseguirlo, cercando schemi pericolosi. Esempi: `bandit` per Python, Semgrep per molti linguaggi.
- **SCA** (*Software Composition Analysis*): controlla le **dipendenze**, come hai fatto con `pip-audit` (capitolo 9).
- **DAST** (*Dynamic Application Security Testing*): prova l'**applicazione in esecuzione**, dall'esterno, come ha fatto ZAP nel capitolo 3.
- **Revisione del codice** da parte di una seconda persona: lenta ma efficace, soprattutto per i difetti di progetto e di autorizzazione che gli strumenti automatici faticano a vedere.
- **Test di penetrazione** da parte di specialisti, su incarico (Libro 6).

Nessuno strumento trova tutto: si combinano. Vanno inseriti nel processo automatico di compilazione e rilascio (*CI/CD*), per essere eseguiti a ogni modifica.

## 10.4 Segnalare e ricevere vulnerabilità

Molte organizzazioni pubblicano una **politica di divulgazione** (spesso nel file `/.well-known/security.txt` del sito) che spiega come segnalare un problema. Alcune hanno programmi di **bug bounty**, che definiscono cosa si può testare e quanto si viene ricompensati. Se trovi una vulnerabilità in un sito che non è tuo: **non sfruttarla**, non scaricare dati, non cercare di "dimostrare" nulla, e segui la politica del sito. Senza una politica chiara, scrivi un messaggio breve e fattuale al contatto di sicurezza (capitolo 10 del Libro 3).

## 10.5 Laboratori legali per esercitarti

Per vedere le vulnerabilità da vicino senza rischi legali esistono applicazioni **volutamente vulnerabili**, create per essere attaccate in locale, e piattaforme online dove l'autorizzazione è parte del gioco:

- **OWASP Juice Shop**: un negozio online moderno con molte vulnerabilità, con una guida ufficiale e una classifica di sfide;
- **DVWA** (*Damn Vulnerable Web Application*) e **OWASP WebGoat**: applicazioni didattiche con livelli di difficoltà;
- **PortSwigger Web Security Academy**: lezioni e laboratori online, gratuiti per la parte principale;
- **TryHackMe**, **Hack The Box** e simili: percorsi guidati. Parti gratuite e a pagamento cambiano nel tempo, quindi controlla.

Regole di igiene per le applicazioni vulnerabili locali:

- avviale **solo sul tuo computer**, associate all'indirizzo `127.0.0.1`, **mai esposte** a Internet o alla rete di casa;
- se puoi, usa una **macchina virtuale** dedicata;
- fermale e cancellale quando hai finito;

- ricorda che le competenze acquisite **valgono solo su sistemi autorizzati**.

## 10.6 Esercizio pratico

**Parte 1: un'analisi statica del tuo codice.** Con l'ambiente Python attivo, nella cartella `~/laboratorio`:

```
 pip install bandit
 bandit -r . -x ./venv
```

Bandit analizza i tuoi file e segnala schemi rischiosi. Dovrebbe segnalare la query costruita con il testo in `db_demo.py` (capitolo 4). Annota: quanti problemi trova, di che gravità, e per quale motivo. Poi correggi uno dei file segnalati (se ce ne sono altri) e ripeti.

**Parte 2: il modello di minaccia di un'applicazione piccola.** Scegli un'applicazione che potresti scrivere (per esempio una lista di spese condivisa con login). Su un foglio:

1. disegna le componenti e i confini di fiducia;
2. compila una tabella STRIDE con una minaccia per ogni lettera;
3. per ogni minaccia indica la categoria della Top 10:2025 più vicina e **un controllo** tra quelli visti nel libro.

**Parte 3: il tuo primo laboratorio.** Segui la guida ufficiale di **OWASP Juice Shop** (cerca "OWASP Juice Shop" e la sua guida) per avviarlo solo in locale. Con Docker il comando indicato dal progetto lega il servizio all'indirizzo locale:

```
 docker run --rm -p 127.0.0.1:3000:3000 bkimminich/juice-shop
```

Se non hai Docker, la guida ufficiale descrive altre strade. Aprilo nel browser su `http://127.0.0.1:3000`, esplora il negozio come un normale utente e poi cerca come primo obiettivo la pagina nascosta del **tabellone dei punteggi** (la prima sfida della guida). Usa gli strumenti per sviluppatori del capitolo 3. Quando hai finito, ferma il contenitore con **Ctrl+C**.

## Verifica del capitolo

1. Cosa significa che un difetto è di progettazione e non di implementazione?
2. Qual è la differenza tra SAST e DAST?
3. Cos'è una SCA e quale strumento hai usato per farla?
4. Cosa fai se trovi una vulnerabilità in un sito che non è tuo?
5. Quali regole di igiene valgono per le applicazioni volutamente vulnerabili?

## Conclusione del Libro 5

Con questo capitolo hai completato un percorso completo sulla sicurezza delle applicazioni web: come funziona un'applicazione, la Top 10:2025, gli strumenti e le regole, l'injection, il cross-site scripting, autenticazione e sessioni, controllo degli accessi, configurazione, dipendenze, errori e log, e il ciclo di sviluppo sicuro. Hai visto le cause degli errori e, soprattutto, come si prevengono.

Il passo successivo è il Libro 6, **Penetration testing**: il metodo con cui i professionisti, su incarico e con un'autorizzazione scritta, verificano la sicurezza di sistemi e applicazioni: ambito e regole d'ingaggio, ricognizione, valutazione delle vulnerabilità, laboratori controllati e, soprattutto, come scrivere un rapporto utile.
