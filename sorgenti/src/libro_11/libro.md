# Capitolo 1: Dal log all'avviso

## Obiettivo del capitolo

Alla fine di questo capitolo saprai descrivere il percorso completo di un evento, dal sistema che lo genera fino all'avviso che l'analista vede, e quali scelte rendono un SIEM utile invece che rumoroso.

## 1.1 Un passo avanti rispetto al Libro 7

Nel Libro 7 hai visto cos'è un SIEM. Qui lo **usi**. Il lavoro di un SOC non è guardare dashboard, ma avere una catena che funziona: dai sistemi giusti arrivano i log giusti, vengono capiti, confrontati con regole sensate e trasformati in avvisi che qualcuno sa gestire.

## 1.2 La catena completa

1. **Generazione**: un sistema scrive un evento (accesso, processo, connessione).
2. **Raccolta**: un **agente** o un inoltro (syslog, Windows Event Forwarding) lo invia.
3. **Parsing e normalizzazione**: l'evento grezzo diventa campi riconoscibili (utente, indirizzo, azione, esito).
4. **Arricchimento**: si aggiungono informazioni (nome del computer, geolocalizzazione dell'indirizzo, reputazione).
5. **Rilevamento**: le regole confrontano gli eventi con condizioni.
6. **Avviso**: si genera un allarme con gravità e contesto.
7. **Triage e risposta**: un analista lo valuta (capitolo 8).
8. **Taratura**: si migliorano regole e fonti (capitolo 7).

Se una fase si rompe, le altre non servono: un'ottima regola su un log che non arriva non scatterà mai.

## 1.3 Normalizzare

Windows scrive "4625", Linux scrive "Failed password", un firewall scrive un'altra cosa ancora. Per scrivere **una sola regola** serve che tutti dicano la stessa cosa con gli stessi nomi di campo: per esempio `utente`, `ip_origine`, `esito`. Formati comuni di campi sono **ECS** (Elastic Common Schema) e i nomi usati dalle regole Sigma.

## 1.4 Le domande prima dell'installazione

Prima di costruire, scegli:

- **cosa vuoi rilevare** (tre casi d'uso bastano per cominciare, vedi il Libro 10, capitolo 10);
- **quali fonti** servono per quei casi d'uso;
- **quanto volume** produrranno e per quanto tempo li conserverai;

- **chi guarderà** gli avvisi e con quale procedura.

Un SIEM senza casi d'uso è un archivio costoso.

## 1.5 Esercizio pratico

Esercizio su carta.

1. Scegli il caso d'uso "password spraying" (Libro 10, capitolo 8) e disegna la catena delle otto fasi, scrivendo per ciascuna cosa succede in concreto (da quale sistema arriva l'evento, quali campi servono, quale regola scatta).
2. Elenca quali **fonti di log** servirebbero (controller di dominio, firewall, VPN, applicazione web).
3. Scrivi tre cose che potrebbero rompere la catena (un agente fermo, un orologio sbagliato, una nuova versione che cambia il formato del log).

## Verifica del capitolo

1. Quali sono le fasi della catena dal log all'avviso?
2. Cosa significa normalizzare i log?
3. Perché si scelgono i casi d'uso prima delle fonti?
4. Cosa succede se un agente smette di inviare log?
5. Perché un SIEM senza casi d'uso è inutile?

# Capitolo 2: Preparare il laboratorio

## Obiettivo del capitolo

Alla fine di questo capitolo avrai pianificato un laboratorio con un server SIEM e due o tre macchine che inviano log, con risorse realistiche per un portatile da 16 GB.

## 2.1 Quale strumento

In questo libro usiamo **Wazuh**, un progetto open source gratuito che combina raccolta, regole, controllo dell'integrità dei file e valutazione delle vulnerabilità, con agenti per Linux e Windows. Altre scelte valide sono **Security Onion** (più pesante, forte sul traffico di rete) e l'**Elastic Stack**. I concetti che impari valgono per tutti.

## 2.2 Le macchine del laboratorio

- **Server SIEM** (VM Ubuntu Server): installa Wazuh (manager, indicizzatore e dashboard). Come ordine di grandezza, la documentazione ufficiale indica per installazioni piccole circa **4 vCPU e 8 GB di RAM**: controlla i requisiti aggiornati sulla pagina di Wazuh.
- **Client Linux** (VM Ubuntu leggera, 2 GB): invia i suoi log.
- **Client Windows** (VM del Libro 10, 4 GB): invia eventi di sicurezza e Sysmon.

Su un portatile da 16 GB le tre VM insieme sono al limite. Strategie:

- avvia **solo il server e un client alla volta**;
- chiudi browser e applicazioni pesanti sull'host;
- riduci le risorse del server **solo se la documentazione lo consente** e accetta che sarà più lento;
- usa il Linux del server stesso come primo "agente" prima di aggiungere Windows.

## 2.3 Rete

Le VM devono comunicare tra loro: usa una **rete interna** o una **rete solo-host** di VirtualBox (con indirizzi del tipo `192.168.56.x`), eventualmente con un secondo adattatore **NAT** per scaricare i pacchetti durante l'installazione. Gli agenti devono raggiungere il server sulle porte indicate dalla documentazione di Wazuh.

Il laboratorio resta isolato dalla tua rete di casa: non esporre il server SIEM a Internet.

## 2.4 Prima di cominciare

- crea **snapshot** prima dell'installazione e dopo la configurazione base;
- annota **indirizzi e nomi** delle macchine nel quaderno;
- assicurati che gli **orologi** siano sincronizzati (Libro 7, capitolo 2);

- tieni a portata di mano la **documentazione ufficiale** di Wazuh: i comandi precisi cambiano con le versioni, e vanno copiati da lì.

## 2.5 Esercizio pratico

1. Crea in VirtualBox la VM `siem` con Ubuntu Server LTS, con le risorse suggerite dalla documentazione di Wazuh per un'installazione piccola, e una seconda interfaccia di rete solo-host.
2. Dopo l'installazione di Ubuntu, assegna un indirizzo statico sulla rete solo-host (per esempio `192.168.56.10`) e verifica con `ip a` e con `ping` dalla VM client.
3. Crea lo snapshot `base`.
4. Scrivi nel quaderno una tabella: macchina, sistema operativo, RAM, indirizzo, ruolo.

## Verifica del capitolo

1. Quali componenti ha un'installazione di Wazuh?
2. Come gestisci le risorse di un portatile da 16 GB con tre VM?
3. Perché serve una rete solo-host o interna?
4. Perché si fa uno snapshot prima di installare?
5. Dove prendi i comandi precisi di installazione e perché?

# Capitolo 3: Installare Wazuh e collegare gli

**agenti**

## Obiettivo del capitolo

Alla fine di questo capitolo avrai un'installazione funzionante di Wazuh e almeno un agente collegato, e saprai verificare che i dati arrivino.

## 3.1 Seguire la guida ufficiale

La procedura più semplice è il **quickstart** (installazione "tutto in uno"), che usa uno script fornito dal progetto. Il comando esatto e la versione cambiano nel tempo: copialo dalla pagina ufficiale (cerca "Wazuh quickstart"), non da un libro. In generale, il percorso è:

1. aggiorna il sistema (`sudo apt update && sudo apt upgrade`);
2. scarica ed esegui lo script di installazione indicato dalla documentazione;
3. alla fine, lo script mostra l'indirizzo della dashboard e **le credenziali generate**: **annotale in un luogo sicuro** (per esempio il tuo gestore di password), perché vengono mostrate una volta sola;
4. apri la **dashboard** dal browser della macchina host, all'indirizzo della VM (`https://192.168.56.10`): il certificato è autofirmato (Libro 9, capitolo 6), quindi il browser mostra un avviso. In laboratorio è atteso; è l'unico caso in cui lo accetti, perché sai chi lo ha generato.

## 3.2 I componenti

- **Manager**: riceve i log dagli agenti, applica le regole e genera gli avvisi.
- **Indicizzatore**: archivia e indicizza gli eventi per cercarli in fretta.
- **Dashboard**: l'interfaccia web.
- **Agente**: programma sui sistemi monitorati, che raccoglie e inoltra eventi e controlla file e configurazioni.

## 3.3 Aggiungere un agente

Dalla dashboard, nella sezione degli agenti c'è una procedura guidata ("Deploy new agent") che genera il comando giusto per il sistema scelto (Linux o Windows), con l'indirizzo del manager già inserito. Copialo ed eseguilo sulla macchina client, poi avvia il servizio dell'agente. Dopo qualche istante l'agente deve comparire come **attivo**.

## 3.4 Verificare

Sul server puoi controllare i servizi:

```
 sudo systemctl status wazuh-manager
 sudo systemctl status wazuh-indexer
 sudo systemctl status wazuh-dashboard
```

Sul client Linux, dopo l'installazione:

```
 sudo systemctl status wazuh-agent
```

Se qualcosa non parte, i log sono in `/var/ossec/logs/ossec.log`, e vanno letti con calma: i problemi più frequenti sono memoria insufficiente, orologi non sincronizzati e porte bloccate.

## 3.5 Esercizio pratico

1. Installa Wazuh seguendo il quickstart ufficiale.
2. Salva le credenziali e apri la dashboard.
3. Collega un **agente Linux** con la procedura guidata e verifica che sia attivo.
4. Se le risorse lo consentono, collega l'**agente Windows** della VM del Libro 10.
5. Crea lo snapshot `wazuh-base`.
6. Nel quaderno annota: versione, indirizzo della dashboard, agenti collegati e un problema che hai incontrato con la sua soluzione.

Se l'installazione non riesce, **non è un fallimento**: annota gli errori, leggi `ossec.log` e chiedimi aiuto con il testo dell'errore.

## Verifica del capitolo

1. Perché si copia il comando di installazione dalla documentazione ufficiale?
2. Cosa fanno manager, indicizzatore, dashboard e agente?
3. Perché il browser avvisa sul certificato e perché in laboratorio è accettabile?
4. Dove si leggono i log del manager?
5. Quali sono i problemi più frequenti dopo l'installazione?

# Capitolo 4: Esplorare i dati

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cercare eventi nella dashboard, filtrare per campi, capire un avviso e collegare ciò che vedi agli eventi dei Libri 7 e 10.

## 4.1 Le sezioni principali

La dashboard di Wazuh ha moduli per **eventi di sicurezza**, **integrità dei file**, **valutazione della configurazione**, **vulnerabilità**, **conformità** e **MITRE ATT&CK**. Per cominciare ti servono soprattutto gli **eventi di sicurezza** e la ricerca.

## 4.2 Leggere un avviso

Ogni avviso contiene, tra l'altro:

- **timestamp** e **agente** (quale macchina);
- **descrizione della regola** e **ID della regola**;
- **livello** (da 0 a 15: più alto significa più grave);
- **gruppi** (per esempio autenticazione, sshd, windows);
- **campi** estratti dall'evento (utente, indirizzo di origine, programma);
- **tecniche MITRE ATT&CK** collegate, quando previste;
- il **log originale** (`full_log`).

Prima domanda sempre: **l'evento è reale e inatteso?** Un avviso non è una prova: è un invito a controllare.

## 4.3 Cercare e filtrare

La ricerca funziona con coppie `campo:valore` e con operatori logici, per esempio:

- `agent.name: "client-linux"`
- `rule.level >= 7`
- `rule.groups: "authentication_failed"`
- `data.srcip: "203.0.113.50"`

Altre abitudini utili: restringere **l'intervallo di tempo**, aggiungere o togliere colonne, salvare ricerche e visualizzazioni, e partire da una domanda ("quali account hanno fallito l'accesso nell'ultima ora?").

## 4.4 Generare eventi in sicurezza

Per esercitarti puoi produrre eventi **innocui** sulle tue VM:

- sul client Linux, accedi con una password **sbagliata** su un account di prova locale o prova `su` con una password errata (genera un evento di autenticazione fallita);
- usa `sudo` con un comando banale;
- crea o rimuovi un utente di prova con `adduser` e `deluser`;
- sul client Windows, blocca e sblocca lo schermo, o sbaglia una password dell'utente di prova.

Il tutto **solo sulle tue macchine di laboratorio**.

## 4.5 Esercizio pratico

1. Genera almeno tre tipi di evento (accesso fallito, uso di `sudo`, creazione di un utente di prova).
2. In dashboard trova gli avvisi corrispondenti. Per ciascuno annota: ID e descrizione della regola, livello, gruppi e il campo che ti dice **chi** e **da dove**.
3. Scrivi tre ricerche (con `campo:valore`) che rispondano a queste domande: "tutti gli avvisi di livello 7 o più", "tutti gli accessi falliti di un agente", "tutti gli eventi con un certo indirizzo".
4. Apri la sezione **MITRE ATT&CK** e osserva quali tecniche compaiono, anche con pochi dati. Che relazione c'è con il Libro 7, capitolo 5?

## Verifica del capitolo

1. Cosa contiene un avviso di Wazuh?
2. Cosa significa il livello di una regola?
3. Come si filtra una ricerca per campo e valore?
4. Perché un avviso non è una prova?
5. Perché si generano eventi di prova solo sulle macchine di laboratorio?

# Capitolo 5: Le regole di Wazuh

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come Wazuh interpreta un log con decoder e regole, come si prova una riga di log con `wazuh-logtest` e come si scrive una regola personalizzata.

## 5.1 Decoder e regole

- Un **decoder** estrae i campi da una riga di log (utente, indirizzo, programma).
- Una **regola** confronta i campi con condizioni e produce un avviso, con **livello** e **gruppi**.
- Le regole possono **dipendere da altre** (`if_sid`) e possono contare quante volte succede qualcosa in un periodo (**frequency** e **timeframe**).

Le regole predefinite stanno nella cartella del ruleset; **le tue** vanno nel file `/var/ossec/etc/rules/local_rules.xml`, che non viene sovrascritto dagli aggiornamenti. Gli ID delle regole personalizzate partono da **100000**.

## 5.2 Provare una riga con wazuh-logtest

Lo strumento `wazuh-logtest` permette di incollare una riga di log e vedere **come viene decodificata** e **quale regola scatta**, senza aspettare l'evento reale. Sul server:

```
 sudo /var/ossec/bin/wazuh-logtest
```

Incolla poi una riga come questa (inventata, con un indirizzo riservato alla documentazione):

```
 Nov 26 10:15:01 lab sshd[1234]: Failed password for invalid user \
 admin from 203.0.113.50 port 51234 ssh2
```

Nota: la riga va incollata **tutta su una riga** (il carattere `\` è solo per l'impaginazione del libro). Lo strumento mostra tre fasi: pre-decodifica, decodifica (con i campi trovati) e regola corrispondente, con ID e livello. **Annota l'ID della regola**: ti serve per la regola personalizzata. Esci con `Ctrl+C`.

## 5.3 Una regola personalizzata

Supponi che `wazuh-logtest` abbia mostrato per l'accesso SSH fallito la regola con ID `NNNN` (sostituisci con il valore reale che hai visto). Vogliamo un avviso di livello alto se **lo stesso indirizzo** produce cinque fallimenti in due minuti. Nel file `local_rules.xml`, dentro il gruppo, aggiungi:

```
 <group name="local,sshd,authentication_failures,">
   <rule id="100100" level="10" frequency="5" timeframe="120">
     <if_matched_sid>NNNN</if_matched_sid>
     <same_source_ip />
     <description>Possibile brute force SSH (5 errori in 2 min)</description>
     <mitre>
       <id>T1110</id>
     </mitre>
   </rule>
 </group>
```

Spiegazione: `frequency` e `timeframe` dicono "cinque eventi in 120 secondi", `if_matched_sid` indica la regola di base da contare, `same_source_ip` richiede lo stesso indirizzo, `mitre` associa la tecnica ATT&CK **T1110** (forza bruta sulle credenziali). Dopo aver modificato il file:

```
 sudo /var/ossec/bin/wazuh-analysisd -t
 sudo systemctl restart wazuh-manager
```

Il primo comando verifica la sintassi delle regole (se non lo trovi nella tua versione, il controllo avviene comunque al riavvio e gli errori sono in `ossec.log`). Controlla sempre il file XML con attenzione: un'etichetta non chiusa impedisce l'avvio del manager. **Fai una copia del file prima di modificarlo.**

## 5.4 Buone pratiche

- **parti da una regola esistente**, non da zero;
- dai agli ID personalizzati un **intervallo tuo** e documentalo;
- **descrizioni chiare**: l'analista deve capire subito cosa è successo;
- **provale** con `wazuh-logtest` prima di metterle in produzione;
- registra **perché** hai creato la regola e chi può cambiarla.

## 5.5 Esercizio pratico

1. Esegui `wazuh-logtest` con la riga di esempio e annota: campi decodificati (utente, indirizzo di origine), ID e livello della regola.
2. Crea la regola personalizzata del paragrafo 5.3 con l'ID reale e riavvia il manager.
3. Genera **cinque tentativi falliti** di accesso sul client Linux (per esempio con `su` e una password sbagliata, sul tuo account di prova) entro due minuti e controlla in dashboard se compare il tuo avviso di livello 10.
4. Cambia `frequency` a 20 e ripeti: cosa succede e cosa significa per i falsi negativi?
5. Scrivi la scheda del caso d'uso (formato del Libro 10, capitolo 10) per questa regola.

Se il manager non riparte, ripristina la copia del file e leggi `ossec.log`: la prima riga di errore indica quasi sempre la riga XML sbagliata.

## Verifica del capitolo

1. Qual è la differenza tra decoder e regola?
2. A cosa serve `wazuh-logtest`?
3. Dove si scrivono le regole personalizzate e da quale ID partono?
4. Cosa fanno `frequency` e `timeframe`?
5. Perché si fa una copia del file prima di modificarlo?

# Capitolo 6: Sigma, regole che viaggiano

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere e scrivere una regola Sigma, cosa significa che è indipendente dallo strumento e come puoi verificarne la logica su dati di prova.

## 6.1 Il problema

Ogni SIEM ha il suo linguaggio di regole (Wazuh XML, Splunk, Elastic, Microsoft). Una regola scritta per uno non funziona sull'altro. **Sigma** è un formato aperto, basato su YAML, per descrivere regole di rilevamento **in modo neutro**: esistono strumenti che le **convertono** nei linguaggi dei vari prodotti.

Analogia: Sigma è come una ricetta scritta in un formato universale, che ogni cucina poi adatta ai propri fornelli.

## 6.2 Anatomia di una regola Sigma

Una regola contiene:

- **title**, **id**, **status**, **description**;
- **logsource**: che tipo di log serve (per esempio prodotto Windows, servizio security);
- **detection**: le **selezioni** (condizioni sui campi) e la **condizione** che le combina;
- **falsepositives**: cosa potrebbe farla scattare per errore;
- **level**: gravità;
- **tags**: tecniche ATT&CK.

Esempio semplice: rilevare la cancellazione del registro Sicurezza (evento 1102).

```
 title: Registro di Sicurezza cancellato
 status: experimental
 description: Rileva la cancellazione del registro eventi Sicurezza
 logsource:
     product: windows
     service: security
 detection:
     selection:
         EventID: 1102
     condition: selection
 falsepositives:
     - Manutenzione pianificata dagli amministratori
 level: high
 tags:
     - attack.defense_evasion
     - attack.t1070.001
```

Salvala come `regola.yml`. Attenzione all'**indentazione** (spazi, non tabulazioni): in YAML conta.

## 6.3 Il repository delle regole

Il progetto Sigma ha un grande archivio pubblico di regole scritte dalla comunità, organizzate per sistema e tecnica. Studiarle è uno dei modi migliori per imparare a scrivere rilevamenti: leggi il campo `description`, la logica e i `falsepositives`. **Prima di usare una regola**, capiscila e provala.

## 6.4 Provare la logica

Gli strumenti ufficiali (come **sigma-cli**) permettono di convertire e controllare le regole: leggi la loro documentazione per l'installazione, perché cambia nel tempo. Per **capire** cosa fa una regola, puoi anche costruire un mini-valutatore in Python che confronta la selezione con alcuni eventi di prova.

## 6.5 Esercizio pratico

Nella cartella `~/laboratorio`, con la regola salvata come `regola.yml` e il modulo PyYAML (`pip install pyyaml`), crea `eventi_win.csv`:

```
 ora,EventID,Computer,Utente
 10:00:01,4624,PC-VENDITE-01,mario
 10:05:12,4672,SRV-FILE-01,admin
 10:07:40,1102,SRV-FILE-01,admin
 10:09:00,4624,PC-VENDITE-02,paola
 11:30:00,1102,PC-MAGAZZINO-03,luca
```

Poi crea `sigma_mini.py`:

```
 import csv
 import yaml
```

```
 with open("regola.yml") as f:
     regola = yaml.safe_load(f)
```

```
 selezione = regola["detection"]["selection"]
 print("Regola:", regola["title"], "| gravita:", regola["level"])
```

```
 with open("eventi_win.csv") as f:
     for evento in csv.DictReader(f):
         corrisponde = all(str(evento[campo]) == str(valore)
                           for campo, valore in selezione.items())
         if corrisponde:
             print("ALLARME", evento["ora"], evento["Computer"],
                   "utente:", evento["Utente"])
```

Eseguilo con `python3 sigma_mini.py`: devi vedere due allarmi. Poi:

1. cambia `EventID` in `4672` nella regola e rilancia: cosa cambia?

2. aggiungi alla regola un falso positivo reale: come lo escluderesti senza perdere i casi veri? (idea: un campo `Utente` di manutenzione noto)
3. scrivi una **seconda regola Sigma** a tua scelta (per esempio account aggiunto a un gruppo con EventID 4732) e adatta il programma per usarla.
4. cerca nell'archivio pubblico di Sigma una regola sullo stesso tema e confronta la tua con quella.

Nota: questo mini-programma è un **giocattolo didattico**: non supporta tutte le funzioni di Sigma (condizioni complesse, modificatori, correlazioni nel tempo). Serve a capire la logica, non a sostituire gli strumenti ufficiali.

## Verifica del capitolo

1. Cos'è Sigma e quale problema risolve?
2. Quali sezioni compongono una regola Sigma?
3. Cosa indica il campo logsource?
4. Perché è utile studiare l'archivio pubblico?
5. Perché il mini-programma non basta per un uso reale?

# Capitolo 7: Taratura, falsi positivi e

**copertura**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai misurare la qualità delle tue regole, ridurre i falsi positivi senza perdere i veri e controllare quali tecniche ATT&CK sono coperte.

## 7.1 Il problema dei troppi avvisi

Un SOC con migliaia di avvisi al giorno ne ignora quasi tutti (*alert fatigue*, Libro 7). Un avviso utile è **raro, comprensibile e azionabile**. Per ottenerlo si tarano le regole in modo continuo.

## 7.2 Le misure

Per ogni regola, dopo che gli analisti hanno classificato gli avvisi come **veri** o **falsi**:

- **precisione** = avvisi veri / tutti gli avvisi. Una regola con il 25% di precisione fa perdere tempo tre volte su quattro;
- **volume**: quanti avvisi al giorno;
- **tempo medio di gestione**;
- **copertura**: quante tecniche ATT&CK rilevi e con quale qualità.

Esiste anche il rovescio: i **falsi negativi** (attacchi non rilevati), più difficili da misurare e che si cercano con test controllati, come gli esercizi di purple team (Libro 7, capitolo 9).

## 7.3 Come si riducono i falsi positivi

- **escludere ciò che è noto e legittimo** (per esempio uno scanner di vulnerabilità interno), ma **documentando** l'eccezione;
- **alzare le soglie** o allungare la finestra, con attenzione a non perdere casi veri;
- **aggiungere contesto** (solo se l'account è privilegiato, solo fuori orario, solo da certe reti);
- **combinare condizioni**: due segnali deboli insieme valgono più di uno solo;
- **graduare** la gravità invece di avvisare tutto allo stesso modo;
- **cambiare o togliere** le regole che non servono, perché ogni regola ha un costo.

## 7.4 Il rischio delle eccezioni

Ogni esclusione è un **punto cieco**: un avversario può camuffarsi da ciò che hai escluso. Per questo le eccezioni vanno **limitate, motivate, datate e riviste**.

## 7.5 La copertura ATT&CK

Lo strumento gratuito **ATT&CK Navigator** (una pagina web di MITRE) permette di colorare le tecniche che rilevi e vedere subito le lacune. Una copertura "verde" va valutata: una tecnica con una sola regola debole non è davvero coperta.

## 7.6 Esercizio pratico

Con dati inventati. Crea `allarmi.csv`:

```
 id,regola,esito
 1,spray,vero
 2,spray,vero
 3,admin_gruppo,falso
 4,admin_gruppo,falso
 5,admin_gruppo,falso
 6,admin_gruppo,vero
 7,log_cancellato,vero
 8,powershell_codificato,falso
 9,powershell_codificato,falso
 10,powershell_codificato,vero
```

E `tara.py`:

```
 import csv
 from collections import defaultdict
```

```
 conteggi = defaultdict(lambda: {"vero": 0, "falso": 0})
 with open("allarmi.csv") as f:
     for r in csv.DictReader(f):
         conteggi[r["regola"]][r["esito"]] += 1
```

```
 print("%-24s %6s %6s %10s" % ("regola", "veri", "falsi", "precisione"))
 for nome, c in sorted(conteggi.items()):
     tot = c["vero"] + c["falso"]
     prec = 100 * c["vero"] / tot
     print("%-24s %6d %6d %9.0f%%" % (nome, c["vero"], c["falso"], prec))
```

Eseguilo: vedrai la precisione di ogni regola (la regola `admin_gruppo` è al 25%, `powershell_codificato` al 33%). Poi:

1. per le due regole peggiori, scrivi **due modifiche concrete** che proporresti (per esempio escludere gli account di manutenzione, limitare agli orari non lavorativi) e **un rischio** di ciascuna;
2. aggiungi al file altri dieci avvisi inventati e osserva come cambia la precisione;
3. apri **ATT&CK Navigator** e colora le tecniche dei tuoi casi d'uso (T1110 forza bruta, T1070.001 cancellazione dei log, T1098 manipolazione degli account). Quali lacune vedi?

## Verifica del capitolo

1. Cosa misura la precisione di una regola?

2. Quali tecniche riducono i falsi positivi?
3. Perché ogni eccezione è un punto cieco?
4. Cosa mostra ATT&CK Navigator?
5. Perché una tecnica con una sola regola debole non è davvero coperta?

# Capitolo 8: Il triage degli avvisi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai gestire un avviso con un metodo ripetibile: capire, verificare, decidere, documentare.

## 8.1 Il flusso

1. **Leggi** l'avviso: regola, gravità, sistema, utente, orario.
2. **Contestualizza**: chi è l'utente? che ruolo ha il sistema? è un orario normale?
3. **Verifica** con altre fonti: altri log dello stesso utente o indirizzo, EDR, firewall, DNS.
4. **Arricchisci**: reputazione dell'indirizzo o del dominio (con cautela, Libro 7, capitolo 6).
5. **Decidi**: falso positivo, attività legittima, sospetto da approfondire, incidente.
6. **Documenta** nel ticket: cosa hai guardato, cosa hai trovato, perché hai deciso così.
7. **Chiudi o escala** secondo la procedura.

## 8.2 Cinque domande rapide

- **È già successo** con questo utente o sistema?
- **È coerente** con il ruolo e l'orario?
- **Cosa è successo prima e dopo** l'evento?
- **Altri sistemi** mostrano lo stesso segnale?
- **Qual è l'impatto peggiore** se è vero?

## 8.3 Quando si escala

Si escala quando c'è un **segnale di compromissione** credibile: accesso riuscito dopo molti fallimenti, account privilegiato da luogo insolito, cancellazione di log, nuovo amministratore non previsto, comunicazioni con indirizzi noti come malevoli. Si segue il **playbook** (Libro 7, capitolo 7) e si avvisa chi di dovere **senza ritardi**.

## 8.4 Gli errori classici

- **chiudere in fretta** perché "di solito è un falso positivo";
- **non scrivere perché** si è deciso così;
- **fidarsi di un solo indicatore**;
- **agire in modo drastico da soli** (spegnere, cancellare) senza seguire la procedura;
- **non migliorare la regola** dopo un falso positivo ripetuto.

## 8.5 Esercizio pratico

Tre avvisi **inventati**. Per ciascuno compila una scheda di triage (data, avviso, contesto, verifiche, decisione, motivazione, azione):

1. *Avviso A*: "Cinque accessi falliti dell'utente `paola` in due minuti, poi un accesso riuscito, dal suo computer abituale, alle 09:10".
2. *Avviso B*: "Un account di backup accede via Remote Desktop alle 03:12 da un indirizzo esterno mai visto".
3. *Avviso C*: "Nuovo utente creato sul server file da un account di manutenzione durante la finestra di intervento concordata, ore 21:00".

Per ciascuno, indica cosa guarderesti **oltre all'avviso** e perché decidi di escalare o di chiudere. Non esiste una risposta unica: conta il ragionamento.

## Verifica del capitolo

1. Quali sono i passi del triage?
2. Quali domande rapide ti poni su un avviso?
3. Quando si escala un avviso?
4. Perché non si chiude in fretta un avviso?
5. Perché si documenta il motivo di una decisione?

# Capitolo 9: Controllo dell'integrità,

**configurazione e vulnerabilità**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai usare le funzioni di Wazuh che vanno oltre i log: controllo dell'integrità dei file, valutazione della configurazione e rilevamento delle vulnerabilità.

## 9.1 Integrità dei file (FIM)

Il **File Integrity Monitoring** controlla file e cartelle importanti e avvisa quando vengono **creati, modificati o cancellati**. Si usa su cartelle di sistema, configurazioni, applicazioni web. Funziona confrontando gli **hash** (Libro 9) con un riferimento: se cambia, si genera un evento.

Il modulo si chiama **syscheck** e si configura nel file `ossec.conf` dell'agente. Su Linux il file è `/var/ossec/etc/ossec.conf`. Per monitorare una cartella di prova in tempo reale, nella sezione `<syscheck>` aggiungi:

```
 <directories realtime="yes">/home/utente/prova</directories>
```

(sostituisci `utente` con il tuo nome utente) e riavvia l'agente:

```
 sudo systemctl restart wazuh-agent
```

## 9.2 Valutazione della configurazione (SCA)

La **Security Configuration Assessment** confronta la configurazione di un sistema con **linee guida** riconosciute (per esempio i benchmark **CIS**). Per ogni controllo dice se è soddisfatto, e perché. È un modo concreto di fare **hardening misurabile**, in linea con quanto visto nel Libro 3 e nel Libro 10.

## 9.3 Vulnerabilità

Il modulo di **rilevamento delle vulnerabilità** confronta il software installato sugli agenti con i database pubblici (CVE). Mostra pacchetti vulnerabili, gravità e versioni corrette. Ricorda ciò che hai imparato nel Libro 6: la gravità non è il rischio, e va letta nel contesto (il sistema è esposto? ha dati importanti?).

## 9.4 Risposta attiva: con prudenza

Wazuh può eseguire **azioni automatiche** (per esempio bloccare un indirizzo per un periodo). È utile ma **rischiosa**: un falso positivo potrebbe bloccare un utente legittimo o il tuo stesso accesso. In laboratorio la puoi provare; in un ambiente vero si introduce con molta cautela, con **eccezioni** per indirizzi importanti, durata breve e approvazione.

## 9.5 Esercizio pratico

**Parte 1: FIM.** Crea la cartella di prova sul client Linux, configura `syscheck` come sopra, riavvia l'agente. Poi:

```
 mkdir -p ~/prova
 echo "contenuto iniziale" > ~/prova/nota.txt
 echo "modifica" >> ~/prova/nota.txt
 rm ~/prova/nota.txt
```

In dashboard, nel modulo di integrità dei file, trova gli eventi di creazione, modifica e cancellazione e annota per ciascuno: agente, file, azione e hash prima e dopo (se presenti).

**Parte 2: SCA.** Apri il modulo di valutazione della configurazione per un agente, scegli un controllo non soddisfatto e annota: descrizione, motivo e rimedio proposto. **Non applicare modifiche** senza averne capito l'effetto.

**Parte 3: vulnerabilità.** Apri il modulo delle vulnerabilità e annota due pacchetti vulnerabili, la loro gravità e la versione corretta. Decidi quali aggiorneresti per primi, motivando secondo il Libro 6, capitolo 5.

## Verifica del capitolo

1. Cosa controlla il FIM e come funziona?
2. Cosa fa la valutazione della configurazione?
3. Perché la gravità di una vulnerabilità non è il rischio?
4. Perché la risposta attiva automatica va usata con prudenza?
5. Quali tipi di file o cartelle vale la pena monitorare?

# Capitolo 10: Progetto finale e ciclo del

**rilevamento**

## Obiettivo del capitolo

Alla fine di questo capitolo avrai ripercorso l'intero ciclo del rilevamento su un caso d'uso tuo e avrai un elemento concreto da mostrare nel portfolio.

## 10.1 Il ciclo del detection engineering

1. **Scegli un obiettivo** (una minaccia o tecnica ATT&CK realistica per la tua organizzazione).
2. **Identifica le fonti** di log necessarie.
3. **Scrivi la regola** (Wazuh e, se utile, Sigma).
4. **Provala** su dati di prova (logtest, mini-programmi, eventi generati in laboratorio).
5. **Valuta i falsi positivi** e tara.
6. **Documenta** la scheda e il playbook di risposta.
7. **Metti in produzione** con un responsabile.
8. **Misura** nel tempo e **migliora**.

## 10.2 Il progetto finale

Scegli **un caso d'uso** e portalo fino in fondo, nel tuo laboratorio. Suggerimenti:

- password spraying su Windows (con i dati e i log dei Libri 10 e 11);
- brute force SSH su Linux (il caso del capitolo 5);
- cancellazione del registro di Sicurezza (capitolo 6);
- modifica di file importanti rilevata con il FIM (capitolo 9).

## 10.3 Il fascicolo del progetto

Prepara una cartella `progetto_rilevamento` con:

1. **scheda del caso d'uso** (nome, tecnica ATT&CK, fonti, logica, soglie, falsi positivi, gravità, azione dell'analista);
2. **regola Wazuh** (XML) e, se vuoi, la sua versione **Sigma** (YAML);
3. **prove**: schermate o estratti di `wazuh-logtest`, avvisi generati, ricerca usata;
4. **taratura**: cosa hai cambiato e perché, con le misure di precisione;
5. **scheda di triage** di un avviso reale o simulato;
6. **playbook** di risposta di cinque passi;

7. **lezioni apprese** e miglioramenti futuri.

Ripulisci tutto da dati personali e da credenziali, e ricordati che i dati devono essere **di laboratorio**. Puoi poi pubblicare il progetto sul tuo portfolio (Libro 7, capitolo 10), senza informazioni riservate.

## 10.4 Esercizio pratico

Completa il progetto finale. Al termine, rispondi per iscritto:

1. quale parte ti ha richiesto più tempo e perché;
2. quale dato ti è mancato per essere più sicuro del rilevamento;
3. cosa cambieresti se la stessa regola dovesse funzionare in un'azienda con mille computer;
4. cosa vorresti approfondire nel Libro 12.

## Verifica del capitolo

1. Quali sono le fasi del ciclo del detection engineering?
2. Perché si prova una regola prima di metterla in produzione?
3. Cosa contiene il fascicolo di un progetto di rilevamento?
4. Perché si misura una regola nel tempo?
5. Come presenteresti questo progetto in un colloquio?

## Conclusione del Libro 11

Hai costruito una catena di rilevamento completa: laboratorio, installazione, esplorazione dei dati, regole Wazuh e Sigma, taratura, triage, controllo dell'integrità e un progetto finale. È esattamente il tipo di esperienza che si racconta in un colloquio per un ruolo da analista SOC junior.

Il passo successivo è il Libro 12, **Indagine e risposta agli incidenti**: analisi forense pratica con strumenti gratuiti, costruzione di una timeline completa e rapporto d'incidente.
