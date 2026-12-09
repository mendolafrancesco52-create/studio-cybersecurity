# Capitolo 1: Il SOC e il lavoro di difesa

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare cos'è un SOC, quali ruoli e livelli esistono e come si svolge una giornata di lavoro di chi difende.

## 1.1 Che cos'è un SOC

Un **SOC** (*Security Operations Center*) è la squadra, con i suoi strumenti e processi, che **osserva i sistemi di un'organizzazione, rileva i segnali di attacco e risponde**. Analogia: è la sala di controllo di un grande edificio, con telecamere, sensori degli allarmi e addetti che decidono cosa è un vero problema e cosa è un falso allarme.

L'obiettivo non è fermare ogni attacco (impossibile), ma **rilevare presto, limitare i danni e imparare** da ciò che succede.

## 1.2 Le persone

- **Analista di primo livello (L1)**: guarda gli avvisi, filtra i falsi allarmi, apre i casi.
- **Analista di secondo livello (L2)**: approfondisce i casi, correla le informazioni, guida la risposta.
- **Livello 3 e threat hunter**: cercano attivamente tracce di attività nascoste, creano nuove regole di rilevamento.
- **Responsabile del SOC** e **incident responder**: coordinano durante gli incidenti.
- **Ingegneri di rilevamento**: costruiscono e mantengono regole e strumenti.

Molte organizzazioni piccole non hanno un SOC proprio e si affidano a un servizio esterno (MDR, *Managed Detection and Response*).

## 1.3 Il ciclo di lavoro

1. **Raccogliere** i dati (log, eventi, traffico).
2. **Rilevare**: regole e analisi segnalano eventi sospetti.
3. **Triage**: decidere se l'avviso è reale e quanto è urgente.
4. **Indagare**: ricostruire cosa è successo.
5. **Rispondere**: contenere, eliminare il problema, ripristinare.
6. **Imparare**: migliorare regole, processi e difese.

## 1.4 Le sfide

- **troppi avvisi** e troppi falsi positivi, che causano stanchezza (*alert fatigue*);
- **dati incompleti**: senza registri non si vede nulla;

- **turni** e lavoro sotto pressione;
- avversari che cambiano tecniche: serve formazione continua.

## 1.5 Esercizio pratico

Esercizio di ricerca e scrittura, senza strumenti.

1. Cerca le descrizioni di tre offerte di lavoro per "SOC analyst" o "analista di sicurezza junior". Annota competenze, strumenti e certificazioni richieste.
2. Su un foglio disegna il ciclo di lavoro del paragrafo 1.3 e, per ciascuna fase, scrivi un esempio per un'ipotetica piccola azienda con un negozio online.
3. Scrivi una riga che spieghi, con parole tue, perché "rilevare presto" è più realistico di "fermare tutto".

## Verifica del capitolo

1. Cos'è un SOC e cosa fa?
2. Qual è la differenza tra analista L1 e L2?
3. Quali sono le fasi del ciclo di lavoro?
4. Cos'è l'alert fatigue?
5. Perché l'obiettivo è rilevare presto e non fermare ogni attacco?

# Capitolo 2: I log, la memoria dei sistemi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa sono i log, da dove vengono e come si leggono in Linux e Windows.

## 2.1 Che cosa sono i log

Un **log** è un registro di eventi: chi ha fatto cosa, quando, da dove e con quale esito. Sono la **memoria** dei sistemi: senza log non si può sapere cosa è successo, e quindi non si può rilevare né ricostruire un incidente (Libro 5, capitolo 9).

Un buon evento di log risponde a: **quando** (data e ora precise, con fuso orario), **chi** (utente o servizio), **cosa** (azione), **dove** (sistema, indirizzo), **esito** (successo o fallimento).

## 2.2 Le fonti

- **Sistemi operativi**: accessi, uso dei privilegi, avvio dei servizi.
- **Applicazioni** e **database**: errori, accessi, operazioni sensibili.
- **Server web**: ogni richiesta ricevuta.
- **Rete**: firewall, router, DNS, proxy, sistemi di rilevamento (Libro 4).
- **Cloud e identità**: accessi, cambi di permessi, uso delle chiavi.
- **Postazioni di lavoro**: antivirus/EDR, eventi dei processi.

## 2.3 Log in Linux

Nelle distribuzioni Debian e Ubuntu trovi i file in `/var/log`, per esempio `auth.log` (accessi e `sudo`), `syslog` (messaggi generali) e i log dei servizi come Nginx o Apache. Le distribuzioni con **systemd** hanno anche il registro `journald`, consultabile con `journalctl`. Alcuni comandi utili (Libro 2):

```
 less /var/log/auth.log
 journalctl -u ssh --since "1 hour ago"
 grep "Failed password" /var/log/auth.log | tail
```

Nota: in WSL2 alcuni di questi servizi possono non esserci, e il capitolo 3 usa perciò un file di prova.

## 2.4 Log in Windows

Windows registra gli eventi nel **Visualizzatore eventi** (*Event Viewer*): `Registri di Windows`, con le sezioni **Sicurezza**, **Sistema** e **Applicazione**. Alcuni identificativi che un analista impara presto:

- **4624**: accesso riuscito;

- **4625**: accesso fallito;
- **4672**: assegnati privilegi speciali a un accesso;
- **4688**: creazione di un processo (se abilitato);
- **4720**: creazione di un account utente.

Lo strumento gratuito **Sysmon** (Microsoft Sysinternals) aggiunge eventi dettagliati sui processi, sulle connessioni di rete e sui file, molto utili per il rilevamento.

## 2.5 I problemi tipici

- **orologi non sincronizzati**: se i sistemi hanno ore diverse, non si può ricostruire la sequenza (si usa NTP);
- **formati diversi**: ogni sistema scrive a modo suo, quindi serve **normalizzare**;
- **rotazione**: i file vecchi vengono cancellati; la **conservazione** va decisa in base a esigenze e norme;
- **dati sensibili** nei log: non vanno registrate password e dati inutili (Libro 5);
- **protezione dei log**: un attaccante può cercare di cancellarli, quindi si inviano a un sistema centrale separato.

## 2.6 Esercizio pratico

**Parte 1: in Windows.** Apri il Visualizzatore eventi (cerca "Visualizzatore eventi" nel menu Start). Vai in `Registri di Windows`, `Sicurezza`, e cerca un evento 4624 (accesso riuscito) e uno 4625 se presente. Apri i dettagli e annota: ora, utente, tipo di accesso, sistema di origine.

**Parte 2: in Ubuntu (WSL2).** Esplora la cartella dei log:

```
 ls -l /var/log
 sudo tail -n 20 /var/log/syslog
```

Se un file non esiste, annotalo: i servizi presenti dipendono dalla configurazione. Scrivi nel quaderno: quali log hai trovato e cosa descrive ognuno.

**Parte 3: riflessione.** Scrivi quali domande si possono risolvere con i log di accesso: "chi ha provato a entrare nel mio sistema ieri?", "da dove?", "con quale esito?".

## Verifica del capitolo

1. Cosa deve dire un buon evento di log?
2. In quale cartella trovi molti log di Linux?
3. Cosa significano gli eventi Windows 4624 e 4625?
4. Perché gli orologi dei sistemi devono essere sincronizzati?
5. Perché si inviano i log a un sistema centrale separato?

# Capitolo 3: Analizzare i log con la riga di

**comando**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai estrarre informazioni da un file di log con `grep`, `awk`, `sort` e `uniq`, e riconoscere uno schema di tentativi di accesso falliti ripetuti.

## 3.1 Perché la riga di comando

Molte indagini cominciano con un file di testo di milioni di righe. Pochi comandi, combinati, permettono di filtrare, contare e ordinare molto più in fretta di scorrere a mano. Li conosci dal Libro 2:

- `grep`: filtra le righe che contengono un testo;
- `awk`: seleziona colonne;
- `sort` e `uniq -c`: ordinano e contano le ripetizioni;
- `|` (pipe): collega l'uscita di un comando all'ingresso del successivo;
- `head` e `tail`: prime e ultime righe.

## 3.2 Una domanda per volta

Un'indagine ordinata parte da una domanda: "quali indirizzi hanno fallito più accessi?". Poi si costruisce il comando un passo alla volta, controllando il risultato a ogni passo.

## 3.3 Esercizio pratico

Per non dipendere dai servizi della tua macchina, creiamo un file di prova con eventi **inventati**. Nella cartella `~/laboratorio` crea `genera_log.py`:

```
 import random
```

```
 random.seed(7)
 utenti = ["mario", "paola", "admin", "luca"]
 ok = ["10.0.0.5", "10.0.0.8", "10.0.0.9"]
 sospetto = "203.0.113.50"
 righe = []
 for i in range(60):
     ora = "10:%02d:%02d" % (i // 2, (i * 7) % 60)
     if i % 3 == 0:
         ip = sospetto
         u = random.choice(["admin", "root", "luca"])
         esito = "FALLITO"
     else:
         ip = random.choice(ok)
         u = random.choice(utenti)
         esito = "OK"
     righe.append("2026-11-26 %s accesso %s utente=%s ip=%s"
                  % (ora, esito, u, ip))
 righe.append("2026-11-26 10:31:10 accesso OK utente=admin ip=" + sospetto)
 open("accessi.log", "w").write("\n".join(righe) + "\n")
 print("creato accessi.log")
```

L'indirizzo `203.0.113.50` appartiene a un intervallo riservato alla documentazione: non corrisponde a nessun sistema reale. Esegui con `python3 genera_log.py`. Poi lavora per domande:

```
 head -5 accessi.log
 grep -c FALLITO accessi.log
 grep FALLITO accessi.log | awk '{print $6}' | sort | uniq -c
 grep FALLITO accessi.log | awk '{print $5}' | sort | uniq -c
 grep "ip=203.0.113.50" accessi.log | tail -5
```

Rispondi nel quaderno:

1. Quanti accessi falliti ci sono?
2. Da quale indirizzo vengono?
3. Quali utenti sono stati provati?
4. Nell'ultima riga dell'elenco con quell'indirizzo c'è qualcosa di importante: cosa e perché?

L'ultima domanda è il punto centrale: una lunga serie di fallimenti seguita da un **successo** sullo stesso indirizzo è un segnale tipico di account compromesso, e va trattato come incidente (capitolo 7).

## Verifica del capitolo

1. A cosa serve `uniq -c` e perché va dopo `sort`?
2. Come si trova l'indirizzo con più accessi falliti?
3. Perché conta che dopo molti fallimenti compaia un successo?

4. Perché si parte da una domanda precisa?
5. Perché l'indirizzo di prova è in un intervallo riservato alla documentazione?

# Capitolo 4: SIEM e raccolta centralizzata

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è un SIEM, come funziona il percorso dei dati e quali strumenti gratuiti puoi usare per esercitarti.

## 4.1 Il problema che risolve

Un'organizzazione ha decine o migliaia di fonti di log. Guardarle una per una è impossibile. Un **SIEM** (*Security Information and Event Management*) le **raccoglie in un punto**, le **normalizza**, permette di **cercare** e di **correlare** eventi di fonti diverse e genera **avvisi**.

Analogia: invece di controllare cento telecamere separate, hai una sala con tutti i monitor e un sistema che avvisa quando due telecamere diverse vedono la stessa persona sospetta.

## 4.2 Il percorso dei dati

1. **Agenti o inoltro**: un programma sul sistema invia i log (per esempio Wazuh agent, Elastic Agent, Beats, syslog).
2. **Raccolta e normalizzazione**: i formati diversi diventano campi comuni (utente, indirizzo, azione, esito).
3. **Archiviazione e indicizzazione**: per ricerche veloci.
4. **Rilevamento**: regole e analisi che producono avvisi.
5. **Visualizzazione e indagine**: cruscotti, ricerche, casi.

## 4.3 Strumenti che puoi provare gratis

- **Wazuh**: piattaforma open source di rilevamento e monitoraggio, con agenti per Linux e Windows.
- **Elastic Stack (ELK)**: raccolta, ricerca e visualizzazione dei log (funzioni di sicurezza variano per versione e licenza).
- **Security Onion**: distribuzione per monitoraggio e analisi del traffico e dei log.
- **Graylog**: raccolta e analisi di log.
- **Splunk Free** e simili: versioni gratuite con limiti.

Funzioni e limiti cambiano nel tempo: leggi la documentazione ufficiale prima di installare. Questi strumenti richiedono risorse: con un portatile da 16 GB è meglio una macchina virtuale con 4-8 GB dedicati e un solo strumento alla volta.

## 4.4 Cosa ti serve per rilevare bene

- **buone fonti**: pochi log mirati valgono più di molti log inutili;
- **qualità dei campi**: se non si capisce chi e quando, la regola non funziona;

- **regole tarate**: troppe regole generano rumore, troppo poche lasciano ciechi;
- **ruoli e responsabilità**: qualcuno deve guardare gli avvisi e agire.

## 4.5 Esercizio pratico

Scegli **uno** tra Wazuh e Security Onion e leggi la guida di avvio rapido ufficiale (cerca il nome del progetto e "quickstart"). Non è obbligatorio installarlo oggi. Nel quaderno rispondi:

1. Quali requisiti hardware indica la guida? Il tuo portatile li soddisfa in una VM?
2. Quali sono i componenti (agente, raccolta, interfaccia)?
3. Quale fonte di log vorresti collegare per prima, e perché?

Se vuoi procedere, crea uno snapshot della VM prima dell'installazione e installa seguendo **solo** la documentazione ufficiale, in una rete isolata (Libro 6, capitolo 6).

## Verifica del capitolo

1. Cos'è un SIEM e che problemi risolve?
2. Cosa significa normalizzare i log?
3. Cosa significa correlare eventi?
4. Perché troppe regole sono un problema?
5. Perché si installa uno strumento alla volta nella VM?

# Capitolo 5: Rilevamento: regole,

**comportamenti e MITRE ATT&CK**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai scrivere una regola di rilevamento semplice, distinguere regole per firme e per comportamento e usare MITRE ATT&CK per descrivere ciò che osservi.

## 5.1 Che cos'è una regola di rilevamento

Una **regola** descrive una condizione che, se si verifica nei dati, genera un avviso. Esempio in linguaggio comune: "se lo stesso indirizzo ha più di cinque accessi falliti in cinque minuti, avvisa".

## 5.2 Firme e comportamenti

- **Per firma**: cerca un elemento noto (un indirizzo cattivo, un nome di file, un testo). È preciso ma si aggira cambiando poco.
- **Per comportamento**: cerca un modello di attività (molti fallimenti seguiti da un successo, un processo insolito che avvia un altro processo). È più robusto ma richiede taratura.
- **Per anomalia**: confronta con ciò che è normale. Utile ma con più falsi positivi.

## 5.3 Il formato Sigma

**Sigma** è un formato aperto per scrivere regole di rilevamento **indipendenti dallo strumento**, che si possono poi convertire per vari SIEM. Esiste un grande archivio pubblico di regole da studiare. Una regola Sigma contiene titolo, descrizione, fonte dei log, condizione, livello di gravità e riferimenti ATT&CK.

## 5.4 MITRE ATT&CK

**ATT&CK** è un catalogo pubblico delle **tattiche** (gli obiettivi dell'avversario, come ottenere l'accesso iniziale o muoversi nella rete) e delle **tecniche** (i modi per raggiungerli) osservate nella realtà. Per un difensore serve a:

- parlare con un linguaggio comune;
- vedere **quali tecniche sai rilevare** e quali no (le lacune);
- assegnare priorità alle regole.

Per esempio, tentativi ripetuti di accesso rientrano nella tattica delle credenziali (*Credential* *Access*).

## 5.5 Falsi positivi e taratura

Ogni regola va **provata** su dati reali o simulati e **tarata**: eccezioni per attività normali (per esempio uno strumento di backup), soglie sensate, descrizione di cosa fare quando scatta. Una regola senza istruzioni per l'analista è un allarme senza piano.

## 5.6 Esercizio pratico

Con il file `accessi.log` del capitolo 3, scrivi un piccolo rilevatore. Crea `rileva.py`:

```
 from collections import Counter
```

```
 SOGLIA = 5
 falliti = Counter()
 riuscito_dopo = set()
```

```
 for riga in open("accessi.log"):
     parti = riga.split()
     esito = parti[3]
     ip = parti[5].replace("ip=", "")
     if esito == "FALLITO":
         falliti[ip] += 1
     elif esito == "OK" and falliti[ip] >= SOGLIA:
         riuscito_dopo.add(ip)
```

```
 for ip, n in falliti.items():
     if n >= SOGLIA:
         print("AVVISO: %s ha %d accessi falliti" % (ip, n))
 for ip in riuscito_dopo:
     print("ALLARME: accesso riuscito dopo molti fallimenti: " + ip)
```

Esegui `python3 rileva.py` e annota il risultato. Poi:

1. cambia `SOGLIA` a 50 e rieseguilo: cosa succede e cosa significa?
2. aggiungi al file un indirizzo "legittimo" con tre errori di password: la regola lo segnala? Quale compromesso hai fatto con la soglia?
3. scrivi in tre righe la **scheda** della regola: descrizione, tattica ATT&CK (accesso alle credenziali), falsi positivi possibili e cosa deve fare l'analista quando scatta.

Cerca infine nel repository pubblico delle regole Sigma una regola sugli accessi falliti e confrontala con la tua.

## Verifica del capitolo

1. Qual è la differenza tra rilevamento per firma e per comportamento?
2. Cos'è Sigma?
3. A cosa serve MITRE ATT&CK a chi difende?
4. Cosa succede se la soglia è troppo bassa o troppo alta?
5. Perché una regola deve avere istruzioni per l'analista?

# Capitolo 6: Monitorare postazioni e rete

## Obiettivo del capitolo

Alla fine di questo capitolo saprai quali segnali osservano le postazioni di lavoro e la rete, cosa sono EDR, IDS e threat intelligence e come si rafforza la visibilità.

## 6.1 Le postazioni (endpoint)

Le postazioni (portatili, server) sono dove molti attacchi lasciano tracce. Gli strumenti principali:

- **antivirus e EDR** (*Endpoint Detection and Response*): osservano i processi, i file e le connessioni, rilevano comportamenti sospetti e permettono di **isolare** una macchina durante un incidente;
- **Sysmon** su Windows e **auditd** su Linux: eventi dettagliati su processi, rete e file;
- **registri di sicurezza** del sistema operativo (capitolo 2).

Cosa rende sospetto un processo? Per esempio un programma di Office che avvia una console di comandi, un processo che parte da una cartella temporanea o un uso insolito di strumenti di amministrazione. Sono **comportamenti** da valutare nel contesto, non prove automatiche.

## 6.2 La rete

Nel Libro 4 hai usato Wireshark e visto IDS e flussi. Per il monitoraggio continuo:

- **IDS/IPS** come **Suricata** o **Snort**: confrontano il traffico con regole e segnalano (o bloccano) attività sospette;
- **Zeek**: produce registri leggibili delle connessioni, delle richieste DNS e HTTP;
- **registri del firewall e del proxy**: chi ha contattato cosa;
- **registri DNS**: ottimi per vedere domini insoliti e malware che cerca di "chiamare casa".

Il traffico cifrato (HTTPS) limita ciò che si vede nel contenuto, ma i **metadati** (chi parla con chi, quando, quanto) restano molto utili.

## 6.3 Il perimetro non basta

Un'organizzazione moderna non ha più un confine netto: lavoro da remoto, cloud, dispositivi personali. Per questo si parla di **zero trust**: nessun accesso è "fidato" per posizione; si verifica identità, stato del dispositivo e permessi a ogni richiesta. Per chi monitora significa dare molta importanza ai **log di identità e di accesso**.

## 6.4 Threat intelligence

La **threat intelligence** è informazione sulle minacce: indicatori (indirizzi, domini, hash di file), tecniche e comportamenti degli avversari. Si usa per arricchire gli avvisi ("questo indirizzo è noto per attività malevola?") e per scrivere regole. Fonti pubbliche: avvisi dei CERT nazionali (in Italia l'ACN/CSIRT Italia), l'elenco CISA KEV, feed come **AlienVault OTX** e **abuse.ch**, servizi come **VirusTotal** (consultazione di reputazione). Gli indicatori **invecchiano in fretta**: un indirizzo oggi malevolo domani può essere di un utente innocente.

## 6.5 Esercizio pratico

**Parte 1: i domini.** Ripeti nel quaderno l'analisi DNS: nel Libro 4 hai visto come leggere le richieste DNS. Elenca tre motivi per cui un dominio può essere sospetto (nome casuale, registrazione recente, richieste molto regolari a intervalli fissi) e uno per cui potrebbe essere innocuo.

**Parte 2: la reputazione, con cautela.** Prendi **un indirizzo o dominio di cui sei certo che sia lecito** (per esempio `wikipedia.org`) e consultane la reputazione su VirusTotal o su un servizio equivalente. Annota quali informazioni dà (anni di registrazione, giudizi dei motori, relazioni). Non caricare mai file con dati personali o riservati su servizi pubblici.

**Parte 3: mappa della visibilità.** Disegna la rete di casa (router, portatile, telefono, TV) e indica per ciascun elemento **quali log produce** e dove li potresti leggere. Dove sei "cieco"?

## Verifica del capitolo

1. Cosa fa un EDR oltre a rilevare?
2. Qual è la differenza tra IDS e IPS?
3. Cosa si può vedere nel traffico HTTPS anche senza decifrarlo?
4. Cosa significa zero trust?
5. Perché gli indicatori di minaccia invecchiano in fretta?

# Capitolo 7: Gestione degli incidenti

## Obiettivo del capitolo

Alla fine di questo capitolo saprai le fasi della gestione di un incidente, cosa fare nelle prime ore e come si scrivono le lezioni apprese.

## 7.1 Evento, avviso, incidente

- **Evento**: qualsiasi cosa osservabile in un sistema.
- **Avviso**: un evento che una regola ha segnalato.
- **Incidente**: un evento (o più) che compromette, o rischia di compromettere, riservatezza, integrità o disponibilità.

Quasi tutti gli avvisi non sono incidenti. Il lavoro dell'analista è decidere quali lo sono.

## 7.2 Le fasi (modello NIST)

1. **Preparazione**: persone, ruoli, strumenti, contatti, piani, esercitazioni.
2. **Rilevamento e analisi**: capire cosa è successo e la portata.
3. **Contenimento**: fermare la diffusione (per esempio isolare un computer, disattivare un account).
4. **Eliminazione**: rimuovere la causa (accessi dell'avversario, malware, vulnerabilità sfruttata).
5. **Ripristino**: riportare i sistemi alla normalità in sicurezza e osservarli.
6. **Lezioni apprese**: riunione senza colpe, miglioramenti.

## 7.3 Le prime ore

- **mantieni la calma** e segui il piano;
- **non spegnere e non cancellare** senza pensarci: perdi prove preziose; spesso è meglio **isolare** dalla rete;
- **scrivi tutto**: ora, azione, chi l'ha fatta (cronologia dell'incidente);
- **conserva le prove** (copie dei log, immagini della memoria o del disco quando serve) con una **catena di custodia**;
- **coinvolgi le persone giuste** in fretta: responsabili, legale, comunicazione;
- **pensa agli obblighi di legge**: in caso di violazione di dati personali il GDPR prevede una notifica al Garante entro 72 ore dalla scoperta, quando ne ricorrono le condizioni, e le norme NIS2 prevedono ulteriori obblighi di segnalazione per i soggetti coinvolti. Si verifica con il responsabile legale.

## 7.4 I piani di risposta (playbook)

Un **playbook** descrive, per un tipo di incidente (phishing, account compromesso, ransomware), i passi da seguire, chi coinvolgere e le decisioni da prendere. Con i playbook la risposta è più rapida e coerente, e le attività ripetitive possono essere automatizzate (**SOAR**).

## 7.5 Comunicare

Durante un incidente la comunicazione conta quanto la tecnica: messaggi **chiari, brevi, veritieri**, con aggiornamenti regolari, senza speculazioni. Un rapporto finale spiega cronologia, causa, impatto, cosa ha funzionato e cosa va cambiato.

## 7.6 Esercizio pratico

Usa il tuo `accessi.log` come "caso". Compila nel quaderno una **scheda d'incidente**:

```
 TITOLO:
 GRAVITA' E MOTIVAZIONE:
 CRONOLOGIA (ora - fatto - fonte):
 ACCOUNT E SISTEMI COINVOLTI:
 CONTENIMENTO (cosa faresti subito):
 ELIMINAZIONE (cosa rimuoveresti o correggeresti):
 RIPRISTINO E VERIFICHE:
 COMUNICAZIONI NECESSARIE:
 LEZIONI APPRESE:
```

Usa la cronologia reale dei fatti del file (i molti fallimenti, poi il successo dell'account `admin` dall'indirizzo `203.0.113.50`). Scrivi poi un **playbook** di cinque passi per "account amministratore con accesso sospetto dopo molti fallimenti".

## Verifica del capitolo

1. Qual è la differenza tra evento, avviso e incidente?
2. Quali sono le fasi della gestione di un incidente?
3. Perché di solito è meglio isolare un sistema che spegnerlo?
4. Cos'è un playbook?
5. Quali obblighi di legge possono scattare in una violazione di dati personali?

# Capitolo 8: Analisi forense di base e ricerca

**delle minacce**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai i principi dell'analisi forense, come si preservano le prove e come funziona la ricerca proattiva delle minacce (*threat hunting*).

## 8.1 Che cos'è l'analisi forense

La **digital forensics** ricostruisce cosa è successo su un sistema partendo dalle tracce digitali, in modo **rigoroso e verificabile**, anche in vista di un uso legale. Si applica a dischi, memoria, log, rete e posta elettronica.

## 8.2 I principi

- **non alterare l'originale**: si lavora su **copie**, verificate con un **hash** (Libro 3) che dimostra che la copia è identica;
- **ordine di volatilità**: prima ciò che sparisce in fretta (memoria, connessioni attive), poi dischi e log;
- **catena di custodia**: chi ha avuto le prove, quando e perché;
- **documentare** ogni azione;
- **competenza e limiti**: in caso di incidenti gravi o rilevanti per la legge si coinvolgono specialisti.

## 8.3 Che cosa si cerca

Una **linea temporale** (*timeline*) che metta in ordine gli eventi di fonti diverse: accesso iniziale, azioni successive, spostamenti, eventuali tentativi di nascondere le tracce. Gli indizi vengono dai log, dai file recenti, dai processi, dai servizi installati o dalle attività pianificate.

## 8.4 Threat hunting

Il **threat hunting** è la ricerca **proattiva** di attività malevola che le regole non hanno segnalato. Si parte da un'**ipotesi** ("se un avversario usasse questa tecnica ATT&CK nella nostra rete, quali tracce lascerebbe?") e si cerca nei dati. Se si trova qualcosa, si apre un incidente; se non si trova, si può trasformare la ricerca in una **nuova regola** di rilevamento. Anche una ricerca senza risultati insegna: dice cosa si vede e cosa no.

## 8.5 Esercizio pratico

**Parte 1: hash e integrità.** In Ubuntu, nella cartella `~/laboratorio`:

```
 cp accessi.log copia_prova.log
 sha256sum accessi.log copia_prova.log
 echo "riga aggiunta" >> copia_prova.log
 sha256sum accessi.log copia_prova.log
```

Annota cosa succede ai due valori hash dopo la modifica e spiega perché l'hash prova che una copia non è stata alterata.

**Parte 2: la timeline.** Dal file `accessi.log` estrai solo gli eventi dell'indirizzo sospetto in ordine:

```
 grep "ip=203.0.113.50" accessi.log | sort | head -20
```

Scrivi nel quaderno una timeline di cinque righe: prima attività, serie di fallimenti, primo successo, account usato e cosa faresti dopo.

**Parte 3: un'ipotesi di caccia.** Formula per iscritto un'ipotesi: "se un avversario provasse a indovinare le password di un account, vedrei nei log...". Indica quali campi useresti per cercare (ora, indirizzo, utente, esito) e quale regola ne potresti ricavare.

## Verifica del capitolo

1. Perché si lavora su copie e non sull'originale?
2. Cos'è la catena di custodia?
3. Cosa significa "ordine di volatilità"?
4. Cos'è il threat hunting e da cosa parte?
5. Cosa puoi fare di una ricerca che non ha trovato nulla?

# Capitolo 9: Difendere e rafforzare

## Obiettivo del capitolo

Alla fine di questo capitolo saprai quali misure rafforzano davvero un'organizzazione, come si misura la maturità della difesa e come si pianificano esercitazioni.

## 9.1 Le misure che contano di più

Dopo gli incidenti, le stesse debolezze tornano sempre. Le misure con il rapporto migliore tra costo ed efficacia:

- **autenticazione a più fattori** su posta, accessi remoti, amministrazione;
- **aggiornamenti** tempestivi di sistemi e applicazioni, con priorità per i sistemi esposti;
- **backup** regolari, **separati dalla rete di produzione** e **provati** con un ripristino vero (la difesa principale contro il ransomware);
- **privilegio minimo** e account amministrativi separati;
- **segmentazione** della rete;
- **inventario** di cosa si possiede: non si difende ciò che non si conosce;
- **formazione** degli utenti contro il phishing, con segnalazioni facili da fare;
- **registrazione e monitoraggio** (capitoli 2-6).

## 9.2 Quadri di riferimento

- **CIS Controls**: elenco ordinato di misure pratiche, con livelli per organizzazioni piccole e grandi.
- **NIST Cybersecurity Framework**: funzioni di governo, identificazione, protezione, rilevamento, risposta e ripristino.
- **ISO/IEC 27001**: standard per un sistema di gestione della sicurezza.
- **NIS2** e **GDPR**: norme europee con obblighi per molte organizzazioni.

Servono come **mappa**: non vanno applicati meccanicamente, ma adattati alle dimensioni e ai rischi.

## 9.3 Misurare

Alcune metriche utili per un SOC: tempo medio di **rilevamento** (MTTD), tempo medio di **risposta** (MTTR), percentuale di falsi positivi, copertura delle tecniche ATT&CK, numero di sistemi senza log. Una metrica serve se porta a **decisioni**; una cifra che nessuno usa è rumore.

## 9.4 Esercitarsi

Le organizzazioni mature simulano gli incidenti prima che accadano:

- **esercitazioni a tavolino** (*tabletop*): si discute un scenario in riunione, senza toccare sistemi;
- **test dei backup** e dei piani di ripristino;
- **purple teaming**: difensori e tester lavorano insieme per verificare quali tecniche vengono rilevate e migliorare le regole (collega i Libri 6 e 7).

## 9.5 Esercizio pratico

**Parte 1: la tua igiene personale.** Controlla nel quaderno, voce per voce: MFA attiva sul tuo account di posta e su quelli importanti? gestore di password? sistemi aggiornati? backup di file importanti, e hai mai provato a ripristinarne uno? Segna "sì/no/da fare" e programma tre azioni per questa settimana.

**Parte 2: esercitazione a tavolino.** Scrivi uno scenario di una pagina per una piccola azienda: "un dipendente apre un allegato sospetto e il suo computer mostra una schermata di richiesta di riscatto". Rispondi: chi avvisi, cosa isoli, cosa verifichi nei backup, quali obblighi di comunicazione ci sono, cosa dici ai clienti.

**Parte 3: una metrica.** Scegli una metrica del paragrafo 9.3 e scrivi come la misureresti con il tuo `accessi.log` (per esempio: quanti minuti passano dal primo fallimento all'avviso?).

## Verifica del capitolo

1. Quali sono tre misure con ottimo rapporto costo-efficacia?
2. Perché i backup devono essere separati e provati?
3. A cosa servono i quadri di riferimento come CIS e NIST?
4. Cos'è un'esercitazione a tavolino?
5. Cos'è il purple teaming?

# Capitolo 10: Carriera nel SOC e prossimi

**passi**

## Obiettivo del capitolo

Alla fine di questo capitolo conoscerai il percorso per lavorare in un SOC, le competenze e le certificazioni utili e come costruire un portfolio difensivo.

## 10.1 Il punto di partenza

Il ruolo di **analista SOC junior** è uno dei più comuni per entrare in cybersecurity. Chi parte da qui impara come sono fatti gli attacchi reali e come appaiono nei dati, competenza che serve anche in seguito per ruoli di penetration testing, risposta agli incidenti o ingegneria del rilevamento.

## 10.2 Le competenze

Reti e Linux (Libri 1, 2 e 4), sicurezza di base (Libro 3), lettura dei log, uno scripting minimo (Python e Bash), ragionamento ordinato, capacità di scrivere note chiare, comunicazione sotto pressione e abitudine a lavorare in squadra e a turni.

## 10.3 Certificazioni

Per orientarti: **CompTIA Security+** (base), **CompTIA CySA+** (analisi), **Blue Team Level 1 (BTL1)**, **GIAC** (come GCIH o GCIA, più costose), e le certificazioni di prodotto (per esempio quelle di Splunk o Microsoft). Prezzi e contenuti cambiano: controlla i siti ufficiali e valuta il rapporto con il ruolo che cerchi.

## 10.4 Laboratori e comunità

- **TryHackMe** (percorso SOC Level 1) e **Blue Team Labs Online**;
- **LetsDefend**: simula la postazione di un analista con avvisi reali da gestire;
- **CyberDefenders**: sfide di analisi forense e di rete;
- dataset pubblici di traffico e log, e gli archivi di regole Sigma;
- la documentazione di Wazuh, Elastic e Security Onion.

## 10.5 Portfolio difensivo

- *write-up* di indagini sui laboratori (rispettando le regole della piattaforma);
- **regole Sigma** scritte e spiegate, con test e falsi positivi;
- script di analisi dei log e piccoli progetti su GitHub;
- un laboratorio domestico documentato (per esempio Wazuh con due macchine);
- piani di risposta e modelli di rapporto d'incidente, con dati inventati.

## 10.6 Esercizio pratico

Scrivi un **piano a sei mesi**: per ciascun mese, un obiettivo di studio, una stanza o un laboratorio da completare e un elemento del portfolio da pubblicare. Nel primo mese includi la lettura della guida di avvio di Wazuh o Security Onion (capitolo 4). Rileggi infine i tuoi sei libri e annota, per ciascuno, un argomento che vuoi ripassare.

## Verifica del capitolo

1. Perché il SOC è un buon punto di partenza?
2. Quali competenze servono a un analista junior?
3. Quali piattaforme ti permettono di esercitarti da analista?
4. Cosa può contenere un portfolio difensivo?
5. Cosa devi controllare prima di scegliere una certificazione?

## Conclusione del Libro 7

Hai visto cos'è un SOC, come si raccolgono e si leggono i log, come funzionano SIEM e regole di rilevamento, come si monitorano postazioni e rete, come si gestisce un incidente, i principi dell'analisi forense e come si rafforza una difesa. Hai anche scritto un piccolo rilevatore tuo, ed è esattamente il tipo di esercizio che fa crescere.

Il passo successivo è il Libro 8, **Analisi del malware**: capire come sono fatti i programmi dannosi e come si studiano in sicurezza, in un laboratorio isolato e con metodi difensivi.
