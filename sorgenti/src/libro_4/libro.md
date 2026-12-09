# Capitolo 1: Perché analizzare il traffico di

**rete**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa significa analizzare il traffico, a cosa serve in sicurezza, quali strumenti userai in questo libro e quali regole legali ed etiche devi rispettare. Preparerai anche l'ambiente di lavoro.

## 1.1 Dai Libri 1, 2 e 3 al Libro 4

Nel Libro 1 hai visto come viaggiano i dati: livelli, indirizzi, porte, protocolli. Nel Libro 2 hai imparato a lavorare in Linux. Nel Libro 3 hai studiato minacce, crittografia e difese. Ora unisci tutto: **guardi i pacchetti che passano nella rete** per capire cosa sta succedendo davvero.

Un'analogia: finora hai studiato come funziona il servizio postale. Ora impari a leggere le buste: mittente, destinatario, peso, tipo di spedizione. In certi casi puoi anche aprirle, ma solo se la busta è tua.

## 1.2 Cos'è l'analisi del traffico

Ogni comunicazione in rete è composta da **pacchetti**. L'**analisi del traffico** consiste nel catturarli e nell'esaminarli: da dove vengono, dove vanno, con quale protocollo, quanti sono, che cosa contengono. Il risultato di una cattura si salva in un file, di solito con estensione `.pcap` o `.pcapng`, che si può riaprire e studiare in seguito.

Serve a quattro scopi principali:

- **Diagnosi**: capire perché una connessione è lenta o non funziona.
- **Rilevamento**: riconoscere attività sospette, come scansioni, tentativi di intrusione o comunicazioni anomale.
- **Indagine**: ricostruire cosa è successo dopo un incidente.
- **Apprendimento**: vedere con i propri occhi come funzionano i protocolli.

Il traffico non mente: un log può essere cancellato, ma i pacchetti sul filo raccontano ciò che è davvero avvenuto. Per questo l'analisi del traffico è una competenza centrale per chi lavora in un SOC o in risposta agli incidenti.

## 1.3 Gli strumenti del libro

- **Wireshark**: lo strumento grafico che già conosci dal Libro 1. Mostra ogni pacchetto, lo scompone per livelli e offre statistiche e filtri potenti.
- **tcpdump**: lo strumento da riga di comando per catturare pacchetti. È leggero ed è presente su quasi tutti i server Linux.

- **tshark**: la versione da terminale di Wireshark. Permette di analizzare i file di cattura con comandi e di inserirli negli script.
- **nmap**: lo strumento di scansione del Libro 3, usato qui per generare traffico da osservare, sempre sulla tua macchina.

## 1.4 Catturare: dove e come

Per vedere un pacchetto bisogna trovarsi su un punto del percorso. Un computer, per impostazione predefinita, cattura i pacchetti **che passano dalla propria scheda di rete**, cioè il traffico suo. Per vedere il traffico di altri dispositivi servono posizioni particolari, come una porta mirror di uno switch.

Si distinguono due modalità:

- **cattura dal vivo**: osservi il traffico mentre passa;
- **analisi di un file**: lavori su una cattura salvata. È la modalità tipica dell'indagine, e permette di rivedere le stesse prove più volte.

Il **traffico cifrato**, come HTTPS, resta cifrato anche nella cattura: vedi chi comunica con chi, quando e quanto, ma non il contenuto. Lo vedrai nel capitolo 8.

## 1.5 Regole legali ed etiche

Catturare il traffico è una forma di **intercettazione**. In molti paesi, Italia compresa, l'intercettazione abusiva di comunicazioni informatiche è un reato. Le regole per questo libro sono semplici:

- cattura **solo traffico tuo**, sul tuo computer o sulla tua rete domestica;
- non catturare su reti di lavoro, scuola, Wi-Fi pubblici o di altre persone senza **autorizzazione scritta**;
- tratta con riservatezza ciò che trovi in una cattura: può contenere indirizzi, nomi di siti visitati e talvolta password;
- non condividere file di cattura fatti sul tuo traffico senza averli ripuliti.

Per esercitarti su traffico di altri, esistono raccolte pubbliche di catture create apposta per l'apprendimento, che vedrai nel capitolo 10.

## 1.6 Esercizio pratico

Prepara l'ambiente. In Ubuntu installa gli strumenti:

```
 sudo apt update
 sudo apt install tcpdump tshark
```

Durante l'installazione di `tshark` compare una domanda su chi può catturare i pacchetti. Scegli **No**: userai `sudo` quando serve.

Controlla le interfacce di rete disponibili:

```
 ip -br link
 sudo tcpdump -D
```

In WSL2 l'interfaccia principale si chiama di solito `eth0`. Annota il nome.

Poi fai la tua prima cattura. Apri **due finestre** di Ubuntu (cerca "Ubuntu" nel menu Start due volte). Nella prima digita:

```
 sudo tcpdump -i eth0 -n -c 6 icmp
```

Nella seconda digita:

```
 ping -c 3 8.8.8.8
```

Nella prima finestra compaiono le richieste e le risposte ping, con il tempo, l'indirizzo di origine e di destinazione. Annota: quanti pacchetti vedi? Quali sono i due indirizzi coinvolti?

Infine, in Windows verifica che Wireshark sia installato (Libro 1, capitolo 9). Se non lo è, scaricalo dal sito ufficiale wireshark.org.

## Verifica del capitolo

1. Cos'è l'analisi del traffico, e a cosa serve?
2. Quali sono tre degli strumenti usati in questo libro?
3. Qual è la differenza tra cattura dal vivo e analisi di un file?
4. Cosa si riesce e cosa non si riesce a vedere in una cattura di traffico HTTPS?
5. Perché non devi catturare traffico su una rete che non è tua?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 2.

# Capitolo 2: Wireshark in pratica

## Obiettivo del capitolo

Alla fine di questo capitolo saprai usare Wireshark con metodo: avviare una cattura, distinguere i due tipi di filtro, leggere un pacchetto, seguire una conversazione e usare le statistiche.

## 2.1 La schermata di Wireshark

Wireshark mostra tre aree principali:

- **Elenco dei pacchetti** (in alto): una riga per pacchetto, con numero, tempo, origine, destinazione, protocollo, lunghezza e un riassunto.
- **Dettaglio del pacchetto** (al centro): il pacchetto scomposto per livelli, dal collegamento dati in alto fino all'applicazione. È la stessa struttura dei modelli OSI e TCP/IP del Libro 1.
- **Byte del pacchetto** (in basso): il contenuto grezzo in esadecimale e in testo.

Selezionando un campo nel dettaglio, vedi evidenziati i byte corrispondenti.

## 2.2 Avviare una cattura

Alla schermata iniziale scegli l'interfaccia che mostra del traffico (nel grafico accanto al nome compare una linea che si muove), per esempio il Wi-Fi o l'Ethernet. Premi il pulsante di avvio, svolgi l'attività da osservare, poi premi l'arresto.

Per salvare la cattura usa il menu **File** e poi **Salva con nome**, e scegli il formato `pcapng`. Una buona abitudine è salvare ogni cattura con un nome chiaro, per esempio `2026-11-26_dns_test.pcapng`.

## 2.3 Due tipi di filtro

È il punto che confonde di più i principianti. Wireshark ha **due** tipi di filtro, con sintassi diverse.

- Il **filtro di cattura** si imposta **prima** di avviare la cattura e decide quali pacchetti vengono registrati. Usa la sintassi BPF, la stessa di `tcpdump`. Esempio: `host 8.8.8.8` oppure `port` `53`. Riduce la quantità di dati, ma i pacchetti scartati sono perduti.
- Il **filtro di visualizzazione** si scrive nella barra in alto, **dopo** la cattura, e decide quali pacchetti mostrare. Non cancella nulla. Esempio: `ip.addr == 8.8.8.8` oppure `dns`.

La barra dei filtri di visualizzazione diventa verde se la sintassi è corretta, rossa se è sbagliata.

## 2.4 I filtri di visualizzazione più utili

- `dns`, `http`, `tls`, `arp`, `icmp`, `tcp`, `udp`: mostrano un protocollo;
- `ip.addr == 8.8.8.8`: tutto il traffico da o verso un indirizzo;
- `ip.src == 192.168.1.10` e `ip.dst == 8.8.8.8`: solo origine o solo destinazione;

- `tcp.port == 443`: traffico su una porta TCP;
- `!(arp or dns)`: esclude due protocolli;
- `ip.addr == 8.8.8.8 and tcp`: combina condizioni con `and`, `or` e `not`;
- `frame contains "password"`: pacchetti che contengono una parola.

Puoi anche fare clic con il tasto destro su un campo e scegliere **Applica come filtro**: è il modo più semplice per imparare la sintassi.

## 2.5 Seguire una conversazione

Un singolo pacchetto dice poco. Per leggere un'intera conversazione, clic destro su un pacchetto e **Segui** e poi **Flusso TCP** (o UDP, o TLS). Wireshark ricostruisce il dialogo tra i due estremi e mostra in colore diverso ciò che dice ciascuno. Con un protocollo non cifrato come HTTP, leggi le richieste e le risposte in chiaro.

## 2.6 Le statistiche

Il menu **Statistiche** fornisce una visione d'insieme, utilissima per capire un file di cattura sconosciuto:

- **Gerarchia dei protocolli**: quali protocolli compaiono e in quale percentuale;
- **Conversazioni**: le coppie di indirizzi che comunicano, con il volume di dati;
- **Endpoint**: gli indirizzi più attivi;
- **Grafico I/O**: l'andamento del traffico nel tempo.

Un'altra funzione utile è **Analizza** e poi **Informazioni esperte**, che segnala anomalie come ritrasmissioni e errori di protocollo.

## 2.7 Esercizio pratico

In Windows apri Wireshark e fai una cattura di circa un minuto mentre navighi su due o tre siti. Poi ferma e salva il file come `prova1.pcapng`.

Esegui questi esercizi, annotando i risultati:

1. Applica il filtro `dns` e conta quante richieste DNS vedi. Quali nomi sono stati richiesti?
2. Applica il filtro `tcp.port == 443`. Quanti pacchetti restano?
3. Apri **Statistiche** e **Gerarchia dei protocolli**: quali sono i tre protocolli più frequenti?
4. Apri **Statistiche** e **Conversazioni**, scheda IPv4: quale indirizzo ha scambiato più dati con il tuo computer?
5. Fai clic destro su un pacchetto TCP e prova a seguire il flusso. Riesci a leggere il contenuto? Perché?

Per l'ultima domanda ricorda cosa hai imparato nel Libro 3 sul protocollo HTTPS.

## Verifica del capitolo

1. Quali sono le tre aree principali della schermata di Wireshark?
2. Qual è la differenza tra filtro di cattura e filtro di visualizzazione?
3. Come si scrive un filtro che mostra solo il traffico da e verso l'indirizzo 8.8.8.8?
4. A cosa serve la funzione Segui flusso TCP?
5. Quale statistica ti dice quali indirizzi hanno scambiato più dati?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 3.

# Capitolo 3: tcpdump e tshark da terminale

## Obiettivo del capitolo

Alla fine di questo capitolo saprai catturare e analizzare il traffico da riga di comando con `tcpdump` e `tshark`, scrivere filtri BPF e salvare e rileggere file di cattura. Sono le competenze che servono quando lavori su server senza interfaccia grafica.

## 3.1 Perché la riga di comando

Un server Linux spesso non ha un'interfaccia grafica, e ci si collega via SSH. In questi casi si cattura con `tcpdump`. Il file prodotto si porta poi su un computer di analisi e si apre con Wireshark, oppure si studia direttamente con `tshark`. Imparare entrambi è un requisito comune in ruoli di sicurezza.

Servono privilegi di amministratore: catturare pacchetti richiede di accedere direttamente all'interfaccia di rete, quindi si usa `sudo`.

## 3.2 tcpdump: le opzioni essenziali

- `-i interfaccia`: l'interfaccia da usare, per esempio `eth0`. Con `-i any` le prende tutte.
- `-n`: non traduce indirizzi e porte in nomi. Rende la cattura più veloce e leggibile.
- `-c numero`: si ferma dopo un certo numero di pacchetti.
- `-w file.pcap`: salva i pacchetti in un file invece di mostrarli.
- `-r file.pcap`: legge un file di cattura.
- `-A`: mostra il contenuto in testo ASCII.
- `-v`: aumenta il livello di dettaglio.
- `-Z utente`: dopo l'avvio usa i permessi di un utente normale, utile per scrivere file nella tua cartella.

## 3.3 I filtri BPF

I filtri di `tcpdump` usano la stessa sintassi dei filtri di cattura di Wireshark. Gli elementi principali sono:

- il protocollo: `tcp`, `udp`, `icmp`, `arp`;
- l'indirizzo: `host 8.8.8.8`, `src host ...`, `dst host ...`;
- la rete: `net 192.168.1.0/24`;
- la porta: `port 53`, `src port 443`, `portrange 8000-8002`;
- gli operatori: `and`, `or`, `not`.

Alcuni esempi:

```
 sudo tcpdump -i eth0 -n port 53
 sudo tcpdump -i eth0 -n host 8.8.8.8 and icmp
 sudo tcpdump -i eth0 -n not port 22
```

Se il filtro contiene simboli speciali della shell, mettilo tra apici.

## 3.4 Leggere una riga di tcpdump

Una riga tipica ha questo aspetto:

```
 10:15:32.123456 IP 192.168.1.10.54321 > 93.184.216.34.443:
   Flags [S], seq 100, win 64240, length 0
```

Si legge così:

- l'**ora** con precisione al microsecondo;
- il protocollo di rete (`IP`);
- **origine** e **destinazione**, ciascuna con indirizzo e porta, separati dal simbolo `>`;
- i **flag TCP**: `S` è SYN, `.` è ACK, `P` è PSH, `F` è FIN, `R` è RST. `[S.]` significa SYN più ACK;
- numeri di sequenza, finestra e lunghezza dei dati.

Nel capitolo 6 userai questi flag per riconoscere l'handshake e le scansioni.

## 3.5 tshark: l'analisi con i filtri di Wireshark

`tshark` usa gli stessi **filtri di visualizzazione** di Wireshark. Le opzioni principali sono:

- `-r file`: legge un file;
- `-Y "filtro"`: applica un filtro di visualizzazione;
- `-T fields -e campo`: stampa solo i campi che scegli, ottimo per gli script;
- `-q -z statistica`: produce statistiche, per esempio `-z conv,tcp` per le conversazioni TCP e `-z io,phs` per la gerarchia dei protocolli;
- `-i interfaccia` e `-w file`: catturano e salvano, come `tcpdump`.

Esempio: estrarre i nomi DNS richiesti da un file, ordinati per frequenza:

```
 tshark -r cattura.pcap -Y "dns.flags.response == 0" \
   -T fields -e dns.qry.name | sort | uniq -c | sort -nr | head
```

Qui ritrovi le pipe del Libro 2: `tshark` produce i dati e `sort`, `uniq` e `head` li ordinano.

## 3.6 Esercizio pratico

Servono due finestre di Ubuntu. Nella prima avvia la cattura e salva in un file:

```
 cd ~/laboratorio
 sudo tcpdump -i eth0 -n -Z "$USER" -w prova.pcap
```

Nella seconda genera un po' di traffico:

```
 ping -c 3 8.8.8.8
 dig www.wikipedia.org
 curl -s -o /dev/null https://www.example.com
```

Se `dig` o `curl` non sono installati, usa `sudo apt install dnsutils curl`. Quando hai finito, torna alla prima finestra e premi **Ctrl+C**: tcpdump indica quanti pacchetti ha catturato.

Ora analizza il file in tre modi:

```
 sudo tcpdump -n -r prova.pcap | head -20
 tshark -r prova.pcap -q -z io,phs
 tshark -r prova.pcap -Y "dns" -T fields -e dns.qry.name | sort | uniq -c
```

Rispondi per iscritto: quanti pacchetti contiene il file? Quali protocolli compaiono? Quali nomi DNS sono stati richiesti? Infine copia il file in Windows con `cp prova.pcap` `/mnt/c/Users/NOME_UTENTE/Documents/`, sostituendo il nome utente di Windows, e aprilo con Wireshark.

## Verifica del capitolo

1. A cosa serve l'opzione `-n` di tcpdump?
2. Come si salva una cattura in un file?
3. Come si scrive un filtro tcpdump per catturare solo il traffico sulla porta 53?
4. Cosa significa `[S.]` in una riga di tcpdump?
5. Quale opzione di tshark estrae solo alcuni campi dai pacchetti?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 4.

# Capitolo 4: Livello 2 e ARP

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come funziona un frame Ethernet, cosa fa il protocollo ARP, come lo vedi nel traffico e come si riconosce un attacco di ARP spoofing. Collegherai questi concetti allo switch e al livello di collegamento del Libro 1.

## 4.1 Il frame Ethernet

Nel capitolo 4 del Libro 1 hai visto che nella rete locale i dispositivi si parlano con gli **indirizzi MAC**. L'unità di dati del livello di collegamento è il **frame** Ethernet. Contiene:

- il **MAC di destinazione** e il **MAC di origine**;
- il campo **EtherType**, che indica quale protocollo trasporta (per esempio IPv4, IPv6 o ARP);
- i dati (il pacchetto IP);
- un controllo di errore.

Il MAC di destinazione `ff:ff:ff:ff:ff:ff` è un indirizzo di **broadcast**: il frame arriva a tutti i dispositivi della rete locale.

## 4.2 Lo switch e la sua tabella

Uno switch impara quale MAC si trova su quale porta guardando l'origine dei frame che riceve, e li salva in una **tabella MAC**. Quando arriva un frame, lo inoltra solo alla porta giusta. Se il MAC è sconosciuto, o è un broadcast, lo invia a tutte le porte.

Una rete locale può essere divisa in **VLAN**: reti virtuali separate sullo stesso switch. Ogni VLAN ha il proprio dominio di broadcast, quindi è un modo per segmentare la rete (come visto nel capitolo 9 del Libro 3). I frame di VLAN diverse portano un'etichetta, definita dallo standard 802.1Q.

## 4.3 ARP: dall'indirizzo IP al MAC

Per inviare un pacchetto a un dispositivo della stessa rete, il tuo computer conosce l'indirizzo IP ma **gli serve il MAC**. Lo ottiene con il protocollo **ARP** (Address Resolution Protocol), in due passi:

1. **Richiesta ARP** (broadcast): "Chi ha l'indirizzo 192.168.1.1? Rispondi a 192.168.1.10".
2. **Risposta ARP** (diretta): "192.168.1.1 si trova al MAC aa:bb:cc:dd:ee:ff".

Il computer salva la risposta nella **cache ARP** per un po' di tempo, ed è quella che vedi con `arp -a` in Windows e con `ip neigh` in Linux. Se il destinatario è fuori dalla rete locale, il computer chiede il MAC del **gateway** e gli consegna il pacchetto.

Un **ARP gratuito** è un annuncio non richiesto con cui un dispositivo comunica il proprio indirizzo, per esempio all'avvio o quando cambia scheda.

## 4.4 Il problema: ARP non ha autenticazione

ARP si fida di chiunque. Un dispositivo può rispondere con un MAC falso, e gli altri lo accettano. Questo permette l'**ARP spoofing** (o ARP poisoning):

1. l'attaccante, sulla stessa rete locale, invia risposte ARP false;
2. dice alla vittima che il MAC del gateway è il proprio MAC (e al gateway che il MAC della vittima è il proprio);
3. il traffico passa dall'attaccante, che può leggerlo o modificarlo: è un attacco **man-in-the-middle**.

## 4.5 Riconoscere e difendersi

Nel traffico, i segnali di ARP spoofing sono:

- **molte risposte ARP non richieste** (senza una richiesta corrispondente);
- **lo stesso indirizzo IP associato a due MAC diversi**, oppure lo stesso MAC associato a molti IP;
- Wireshark segnala spesso "duplicate IP address detected" tra le informazioni esperte.

Le difese principali:

- **cifratura end-to-end** (HTTPS, SSH, VPN): anche se il traffico è intercettato, resta illeggibile;
- **Dynamic ARP Inspection** e **port security** sugli switch gestiti, che bloccano risposte ARP incoerenti;
- **voci ARP statiche** per i dispositivi critici, come il gateway, quando è pratico;
- **segmentazione** della rete in VLAN, per limitare chi può parlare con chi;
- **monitoraggio** con strumenti come `arpwatch`, che segnala cambiamenti di associazione.

In IPv6 il ruolo di ARP è svolto da un meccanismo diverso, il **Neighbor Discovery**, che ha problemi simili.

## 4.6 Esercizio pratico

In Windows avvia Wireshark, scegli la scheda attiva e applica il filtro di visualizzazione `arp`. In un Prompt dei comandi **eseguito come amministratore** digita:

```
 arp -a
 arp -d *
 ping 192.168.1.1
 arp -a
```

Se il tuo gateway è diverso, usa il suo indirizzo (Libro 1, capitolo 8). Il comando `arp -d *` svuota la cache, così il ping costringe il computer a fare una nuova richiesta ARP. Cerca in Wireshark la richiesta e la risposta e annota:

1. quale indirizzo MAC di destinazione ha la richiesta?
2. quale MAC compare nella risposta, e a quale dispositivo appartiene?
3. la risposta è inviata in broadcast o direttamente?

Poi osserva la cache ARP in Linux:

```
 ip neigh
 sudo ip neigh flush all
 ping -c 1 $(ip route | awk '/default/ {print $3}')
 ip neigh
```

In WSL2 vedrai solo il gateway virtuale di Windows, perché la rete è un'altra (Libro 2, capitolo 9). Per l'esercizio completo è più utile l'analisi in Windows.

## Verifica del capitolo

1. Quali informazioni contiene un frame Ethernet?
2. A cosa serve ARP?
3. Perché la richiesta ARP è inviata in broadcast?
4. Come funziona un attacco di ARP spoofing?
5. Indica due segnali o due difese contro l'ARP spoofing.

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 5.

# Capitolo 5: IP, ICMP e routing

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere un'intestazione IP, capire cos'è il TTL, conoscere i principali messaggi ICMP e spiegare come funziona `traceroute`. Imparerai anche perché ICMP è utile ai difensori e anche agli attaccanti.

## 5.1 L'intestazione IP

Ogni pacchetto IP inizia con un'intestazione che il router legge per decidere dove inviarlo. I campi più importanti sono:

- **indirizzo di origine** e **di destinazione**;
- **TTL** (Time To Live): un contatore che viene diminuito di 1 a ogni router. Quando arriva a 0 il pacchetto viene scartato. Evita che un pacchetto giri all'infinito in caso di errore;
- **protocollo**: indica cosa c'è dentro. Il valore 1 è ICMP, 6 è TCP, 17 è UDP;
- **lunghezza**, **identificativo** e **flag di frammentazione**: servono a gestire pacchetti troppo grandi per un collegamento;
- **checksum**: un controllo di errore sull'intestazione.

In Wireshark apri il livello "Internet Protocol" di un pacchetto e ritrovi questi campi uno per uno.

## 5.2 MTU e frammentazione

Ogni collegamento ha una dimensione massima di pacchetto, la **MTU**, che su Ethernet è di solito 1500 byte. Un pacchetto più grande viene **frammentato** in pezzi più piccoli, che il destinatario riassembla. La frammentazione anomala è un vecchio trucco usato per eludere i controlli di sicurezza, perché alcuni sistemi non riassemblavano bene i frammenti.

## 5.3 ICMP: il protocollo dei messaggi di controllo

**ICMP** (Internet Control Message Protocol) non trasporta i dati degli utenti: serve a segnalare errori e a diagnosticare la rete. I messaggi più importanti sono identificati da un **tipo**:

- **Tipo 8**: richiesta di eco (**echo request**), quella inviata dal comando `ping`;
- **Tipo 0**: risposta di eco (**echo reply**);
- **Tipo 3**: destinazione irraggiungibile, con vari codici (rete, host, porta irraggiungibile);
- **Tipo 11**: tempo superato (**time exceeded**), inviato da un router quando il TTL arriva a 0.

## 5.4 Come funziona traceroute

Ora puoi capire il comando `tracert` del Libro 1. Il trucco è usare il TTL:

1. il computer invia un pacchetto con **TTL = 1**. Il primo router lo riduce a 0, lo scarta e risponde con **ICMP tempo superato**: ecco l'indirizzo del primo router;

2. il computer invia poi un pacchetto con **TTL = 2**: lo scarta il secondo router, che risponde allo stesso modo;
3. si continua aumentando il TTL, finché il pacchetto arriva a destinazione.

Windows invia richieste di eco ICMP, mentre Linux per impostazione predefinita invia pacchetti UDP verso porte alte. Ecco perché gli asterischi `* * *` non indicano sempre un guasto: alcuni router non rispondono ai messaggi.

## 5.5 Il TTL come indizio

I sistemi operativi usano valori iniziali di TTL diversi. Comunemente Linux parte da **64**, Windows da **128** e molti apparati di rete da **255**. Vedendo il TTL di un pacchetto ricevuto, e sapendo che ha attraversato qualche router, si può **stimare** il sistema di origine. È un'indicazione approssimativa, non una prova.

## 5.6 ICMP e sicurezza

- **Ricognizione**: un attaccante usa `ping` su un intero intervallo di indirizzi per scoprire quali sono attivi (**ping sweep**).
- **Mappatura della rete**: `traceroute` rivela la struttura dei router.
- **Tunneling ICMP**: dati nascosti dentro i pacchetti di eco, per far passare traffico che altrimenti verrebbe bloccato. Si riconosce da pacchetti ICMP insolitamente grandi o molto frequenti.
- **Attacchi di inondazione** (ICMP flood): troppi pacchetti di eco per saturare un servizio.

Bloccare tutto ICMP è però un errore: alcuni messaggi sono necessari al funzionamento della rete. Di solito si limita, senza vietarlo del tutto.

## 5.7 Esercizio pratico

In Windows avvia Wireshark con il filtro di visualizzazione `icmp`. In un Prompt dei comandi digita:

```
 ping 8.8.8.8
 tracert 8.8.8.8
```

In Wireshark rispondi alle domande:

1. Qual è il valore del TTL nella richiesta di eco? E nella risposta?
2. Quanti messaggi di tipo 11 (Time-to-live exceeded) vedi durante il `tracert`? Da quali indirizzi arrivano?
3. Confronta con l'elenco delle tappe mostrato da `tracert`: coincidono?

In Linux installa traceroute e osserva lo stesso fenomeno con `tcpdump`. Usa due finestre. Nella prima:

```
 sudo apt install traceroute
 sudo tcpdump -i eth0 -n icmp
```

Nella seconda:

```
 traceroute -n 8.8.8.8
 ping -c 1 -t 1 8.8.8.8
```

L'ultimo comando invia un solo ping con TTL 1: dovresti vedere comparire il messaggio "time exceeded" del primo router, che in WSL2 è il gateway virtuale di Windows.

## Verifica del capitolo

1. A cosa serve il campo TTL dell'intestazione IP?
2. Cosa indica un messaggio ICMP di tipo 11?
3. Spiega con parole tue come funziona `traceroute`.
4. Perché a volte `traceroute` mostra asterischi senza che ci sia un guasto?
5. Indica due modi in cui ICMP può essere sfruttato da un attaccante.

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 6.

# Capitolo 6: TCP in profondità e scansioni

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere l'handshake TCP nel traffico, interpretare i flag e i numeri di sequenza, riconoscere una connessione chiusa o anomala, e distinguere una scansione di porte da una connessione normale.

## 6.1 Il ripasso dall'esterno

Nel capitolo 6 del Libro 1 hai visto che TCP stabilisce una connessione con il **three-way handshake**. Ora lo osservi nei pacchetti. Ogni segmento TCP ha un'intestazione con campi che puoi leggere in Wireshark:

- **porta di origine** e **porta di destinazione**;
- **numero di sequenza**: la posizione dei dati inviati nel flusso;
- **numero di acknowledgment**: il prossimo byte che chi riceve si aspetta;
- **flag**: bit che indicano lo scopo del segmento;
- **finestra** (window): quanti dati il ricevente può ancora accettare.

## 6.2 I flag TCP

- **SYN**: avvia la connessione e sincronizza i numeri di sequenza;
- **ACK**: conferma la ricezione. Quasi tutti i segmenti dopo il primo lo portano;
- **PSH**: chiede di consegnare subito i dati all'applicazione;
- **FIN**: chiude la connessione in modo ordinato;
- **RST**: interrompe la connessione bruscamente, o rifiuta un tentativo di connessione;
- **URG**: segnala dati urgenti (raro).

## 6.3 L'handshake nei pacchetti

Una connessione normale appare così:

1. il client invia un segmento **SYN** (flag `[S]`);
2. il server risponde **SYN-ACK** (`[S.]`);
3. il client conferma con **ACK** (`[.]`).

Poi si scambiano i dati, con segmenti `[P.]` (dati e conferma) e `[.]` (solo conferma). La chiusura ordinata avviene con **FIN**: ciascun lato invia un segmento `[F.]` e riceve la conferma. Un **RST** (`[R]` o `[R.]`) indica invece una chiusura immediata o un rifiuto.

Le connessioni che vedi con il comando `ss` hanno stati che corrispondono a queste fasi: `LISTEN` (in attesa), `SYN-SENT` e `SYN-RECV` (handshake in corso), `ESTAB` (stabilita), `FIN-WAIT` e `TIME-WAIT` (in chiusura).

## 6.4 Segnali di problemi

Alcuni fenomeni nel traffico TCP indicano problemi di rete o di sicurezza:

- **Ritrasmissioni**: lo stesso segmento inviato più volte, segno di perdita di pacchetti o di congestione. In Wireshark: filtro `tcp.analysis.retransmission`.
- **Molti RST**: un servizio che rifiuta connessioni, un firewall attivo, o una scansione di porte.
- **Handshake incompleti**: tanti SYN senza il successivo ACK.
- **Finestra a zero**: il ricevente non riesce più a ricevere dati e chiede di fermarsi.

## 6.5 Come appare una scansione di porte

Quando usi `nmap` (Libro 3, capitolo 9), generi traffico ben riconoscibile. I due tipi principali:

- **Scansione connect** (`-sT`): completa l'intero handshake con ogni porta. È rumorosa e lascia tracce nei log del servizio.
- **Scansione SYN** (`-sS`, richiede privilegi di amministratore): invia solo un SYN. Se la porta è **aperta**, il server risponde SYN-ACK e lo scanner invia un **RST** senza completare. Se è **chiusa**, il server risponde con RST. Se un firewall scarta il pacchetto, **non arriva nessuna risposta**. Per questo si chiama scansione "half-open".

Nel traffico, una scansione si riconosce da:

- **un solo indirizzo di origine** che invia SYN verso **molte porte diverse** in pochissimo tempo;
- una grande quantità di **RST** di risposta;
- **dimensioni dei pacchetti uguali** e porte in sequenza o in ordine casuale.

Un filtro utile in Wireshark per trovare i tentativi di connessione è `tcp.flags.syn == 1 and` `tcp.flags.ack == 0`.

## 6.6 SYN flood

Un **SYN flood** è un attacco di tipo DoS: l'attaccante invia moltissimi SYN, spesso con indirizzi di origine falsificati, senza mai completare l'handshake. Il server riserva risorse per ogni connessione in sospeso e finisce per non poterne più accettare di nuove. Si contrasta con tecniche come i **SYN cookies**, i limiti di velocità e i sistemi anti-DDoS.

## 6.7 Esercizio pratico

Usa due finestre di Ubuntu. Nella prima avvia un piccolo server web locale, raggiungibile solo dal tuo computer:

```
 cd ~/laboratorio
 python3 -m http.server 8000 --bind 127.0.0.1 &
```

Il simbolo `&` lo manda in background. Nella stessa finestra avvia la cattura sull'interfaccia di loopback:

```
 sudo tcpdump -i lo -n 'tcp port 8000'
```

Nella seconda finestra fai una richiesta:

```
 curl -s http://127.0.0.1:8000/ > /dev/null
```

Nella prima finestra premi **Ctrl+C** per fermare la cattura e osserva i flag: dovresti vedere `[S]`, `[S.]`, `[.]` (handshake), poi `[P.]` e infine `[F.]`. Annota la sequenza.

Poi simula una scansione. Avvia di nuovo la cattura, questa volta sull'intervallo di porte 8000-8002:

```
 sudo tcpdump -i lo -n 'tcp portrange 8000-8002'
```

E nella seconda finestra:

```
 sudo nmap -sS -p 8000-8002 127.0.0.1
```

Poi ferma la cattura con **Ctrl+C**. Osserva cosa risponde la porta 8000 (aperta) e cosa le porte 8001 e 8002 (chiuse), e cosa fa lo scanner subito dopo la risposta della porta aperta. Rispondi per iscritto: come riconosceresti questa scansione in una cattura di rete?

Quando hai finito, ferma il server:

```
 kill %1
```

Se il comando non lo trova, usa `pkill -f "http.server"`.

## Verifica del capitolo

1. Quali sono i tre segmenti dell'handshake TCP e quali flag portano?
2. Cosa indica un RST?
3. Cosa distingue una scansione SYN da una connessione normale?
4. Cosa fa un attacco SYN flood?
5. Quale filtro di Wireshark trova i segmenti SYN che non sono risposte?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 7.

# Capitolo 7: DNS e DHCP nel traffico

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere una richiesta e una risposta DNS, interpretare i codici di errore, riconoscere i segnali di abusi come il tunneling DNS, e capire come funziona il DHCP, il protocollo che assegna gli indirizzi nella rete locale.

## 7.1 Il DNS come fonte di indizi

Nel capitolo 5 del Libro 1 hai visto che il DNS traduce i nomi in indirizzi IP. Quasi ogni attività su Internet inizia con una richiesta DNS, e per i difensori è una fonte preziosa: ti dice **quali nomi** un computer sta cercando di raggiungere, anche quando il resto del traffico è cifrato.

Il DNS usa di norma la porta **53** su **UDP**. Passa a **TCP** quando la risposta è troppo grande.

## 7.2 Domande e risposte

Un messaggio DNS contiene:

- un **identificativo** che collega la risposta alla domanda;
- un indicatore di **domanda o risposta**;
- il **nome** richiesto e il **tipo di record**: A (IPv4), AAAA (IPv6), MX (posta), NS (server dei nomi), TXT (testo), CNAME (alias);
- nelle risposte, il **codice di risultato** e i record.

I codici di risultato più importanti sono:

- **NOERROR**: la richiesta è andata a buon fine;
- **NXDOMAIN**: il nome non esiste;
- **SERVFAIL**: il server ha avuto un errore nel rispondere;
- **REFUSED**: il server ha rifiutato la richiesta.

In Wireshark il filtro `dns.flags.rcode != 0` mostra tutte le risposte con un errore.

## 7.3 Abusi del DNS

Poiché quasi tutte le reti lasciano passare il DNS, è un canale che gli attaccanti sfruttano. I segnali da cercare:

- **Tunneling DNS**: dati nascosti dentro le richieste, per esempio come sottodomini molto lunghi e dall'aspetto casuale (`a8f3k29xq...esempio.com`), oppure molte richieste di tipo TXT. Serve a far uscire dati o a comunicare con un server di controllo aggirando i filtri.
- **DGA** (Domain Generation Algorithm): alcuni malware generano ogni giorno centinaia di nomi dall'aspetto casuale per trovare il proprio server. Nel traffico compaiono **molte richieste verso nomi che non esistono**, quindi molti NXDOMAIN.

- **Volume anomalo**: un singolo dispositivo che fa migliaia di richieste.
- **Server DNS non previsto**: richieste inviate a un server diverso da quello della rete. Può indicare un malware che aggira il DNS aziendale.

## 7.4 DNS cifrato

Oggi il DNS può essere cifrato: **DoT** (DNS over TLS, porta 853) e **DoH** (DNS over HTTPS, porta 443). Protegge la privacy dell'utente, ma rende più difficile per le reti aziendali vedere e filtrare le richieste. Per questo molte organizzazioni controllano quali risolutori DNS sono ammessi.

## 7.5 DHCP: come si ottiene un indirizzo

Quando colleghi un dispositivo alla rete, non devi configurare a mano indirizzo, gateway e DNS: lo fa il **DHCP** (Dynamic Host Configuration Protocol), di solito il router di casa. Usa UDP con la porta 67 sul server e la 68 sul client. La procedura ha quattro passi, abbreviati con la sigla **DORA**:

1. **Discover**: il client invia in broadcast "c'è un server DHCP?";
2. **Offer**: il server propone un indirizzo;
3. **Request**: il client lo richiede formalmente;
4. **Acknowledge**: il server conferma, con la durata del prestito (lease), il gateway e i server DNS.

## 7.6 DHCP e sicurezza

DHCP non ha autenticazione, quindi due rischi sono classici:

- **Server DHCP non autorizzato** (rogue DHCP): un dispositivo malevolo risponde per primo e assegna alle vittime l'attaccante come gateway o come server DNS, per intercettare o deviare il traffico.
- **Esaurimento degli indirizzi** (DHCP starvation): richieste continue con MAC falsi finché non restano indirizzi liberi.

Le difese principali sono il **DHCP snooping** sugli switch gestiti, che ammette risposte DHCP solo dalle porte autorizzate, e il monitoraggio delle risposte inattese. Nel traffico, un secondo server DHCP che risponde (due Offer diversi) è un campanello d'allarme.

## 7.7 Esercizio pratico

In due finestre di Ubuntu. Nella prima avvia la cattura DNS:

```
 sudo tcpdump -i any -n port 53
```

Nella seconda esegui:

```
 dig www.wikipedia.org
 dig nome-che-non-esiste-12345.com
 dig wikipedia.org MX +short
 dig wikipedia.org TXT +short
```

Se `dig` non è installato, usa `sudo apt install dnsutils`. Poi premi **Ctrl+C** nella prima finestra e osserva le richieste e le risposte e rispondi:

1. Quanti tipi di record diversi hai richiesto?
2. Qual è la risposta alla richiesta del nome inesistente? Cerca la parola NXDOMAIN nell'output di `dig` (è nella riga di stato).
3. Su quale protocollo di trasporto viaggiano queste richieste?

In Windows apri Wireshark con il filtro `dns` e visita alcuni siti. Poi applica `dns.flags.rcode !=` `0` e verifica se ci sono errori. Annota se ne trovi e per quali nomi.

Per il DHCP, in Wireshark usa il filtro `bootp`, e in un Prompt dei comandi come amministratore digita `ipconfig /renew`. Potresti perdere la connessione per un istante. Cerca i pacchetti Request e Acknowledge e annota l'indirizzo assegnato e la durata del lease.

## Verifica del capitolo

1. Su quale porta e protocollo viaggia di norma il DNS?
2. Cosa significa il codice NXDOMAIN?
3. Quali sono due segnali di un possibile tunneling DNS?
4. Quali sono i quattro passi del DHCP?
5. Perché un secondo server DHCP nella rete è un rischio?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 8.

# Capitolo 8: HTTP e TLS nel traffico

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere una richiesta e una risposta HTTP, vedere con i tuoi occhi perché HTTP non è sicuro, riconoscere l'handshake TLS nei pacchetti e capire quali informazioni restano visibili anche con HTTPS.

## 8.1 Com'è fatto HTTP

HTTP è un protocollo a testo. Una **richiesta** contiene:

- una riga iniziale con il **metodo**, il percorso e la versione, per esempio `GET /index.html` `HTTP/1.1`;
- le **intestazioni** (header), come `Host`, `User-Agent` e `Cookie`;
- una riga vuota e, se serve, un **corpo**.

I metodi principali sono **GET** (chiede una risorsa) e **POST** (invia dati, come un modulo). La **risposta** inizia con un **codice di stato**:

- **2xx**: successo (200 OK);
- **3xx**: reindirizzamento (301, 302);
- **4xx**: errore del client (403 vietato, 404 non trovato);
- **5xx**: errore del server (500, 503).

## 8.2 Perché HTTP non è sicuro

Poiché tutto viaggia in chiaro, chiunque sia sul percorso legge ogni parte: indirizzi visitati, cookie di sessione, dati dei moduli e anche le password. Il metodo di autenticazione più semplice, la **Basic**, non è una cifratura: invia `utente:password` solo **codificato in Base64**, che hai visto nel capitolo 6 del Libro 3 essere una semplice codifica reversibile da chiunque.

I **cookie di sessione** rubati sono un altro rischio: chi li copia può spacciarsi per l'utente senza conoscere la password. Per questo i cookie importanti hanno gli attributi `Secure` (solo su HTTPS) e `HttpOnly` (non leggibili da script).

## 8.3 L'handshake TLS nei pacchetti

Con HTTPS, dopo l'handshake TCP, inizia l'handshake TLS descritto nel capitolo 7 del Libro 3. Nei pacchetti compaiono:

- **Client Hello**: il client dice quali versioni e algoritmi supporta. Contiene anche l'indicazione del **nome del sito richiesto** (SNI, Server Name Indication), che di solito è **in chiaro**;
- **Server Hello** e il **certificato**: con TLS 1.2 il certificato viaggia in chiaro e puoi leggerlo. Con **TLS 1.3**, la maggior parte dell'handshake successivo è cifrata;
- da quel momento i dati sono mostrati come **Application Data**, illeggibili.

Il filtro di Wireshark per il primo messaggio è `tls.handshake.type == 1`.

## 8.4 Cosa resta visibile con HTTPS

Anche con il contenuto cifrato, un osservatore vede ancora dei **metadati**:

- **chi comunica con chi**: indirizzi IP di origine e destinazione;
- il **nome del sito** (tramite SNI e le richieste DNS);
- **quando** e **per quanto tempo**;
- **quanti dati** vengono scambiati e con che ritmo.

Questi dati bastano a volte a dedurre molto: un computer che contatta ogni minuto lo stesso indirizzo sconosciuto, con piccoli pacchetti regolari, è un indizio sospetto, anche se non si legge nulla. Esistono anche **impronte** dei client TLS (come JA3), calcolate sui parametri del Client Hello, che permettono di riconoscere quale software ha originato la connessione.

Esiste un'estensione chiamata **Encrypted Client Hello** che cifra anche il nome del sito. Si sta diffondendo, ma la sua adozione è ancora parziale.

## 8.5 Ispezione del traffico cifrato

Alcune aziende decifrano il traffico HTTPS in uscita con un **proxy di ispezione**. Il dispositivo si interpone, e i computer dell'azienda si fidano del certificato del proxy perché installato come autorità. È una pratica legittima nei sistemi aziendali, con regole e avvisi chiari, ma sposta la fiducia sul proxy e va protetta con cura. Se vedi un certificato emesso da un'autorità sconosciuta mentre sei su una rete che non è la tua, è un segnale d'allarme (capitolo 7 del Libro 3).

## 8.6 Esercizio pratico

Parte 1: vedere HTTP in chiaro, in sicurezza, sul tuo computer. Usa due finestre di Ubuntu. Nella prima avvia il server locale e la cattura:

```
 cd ~/laboratorio
 python3 -m http.server 8000 --bind 127.0.0.1 &
 sudo tcpdump -l -i lo -n -A 'tcp port 8000' \
   | grep -iE "GET|Host|Authorization"
```

Nella seconda finestra invia una richiesta con credenziali inventate:

```
 curl -u mario:segreto123 http://127.0.0.1:8000/ > /dev/null
```

Nella prima finestra premi **Ctrl+C**: compaiono la riga `GET`, l'intestazione `Host` e l'intestazione `Authorization: Basic ...`. Copia la stringa che segue la parola `Basic` e decodificala:

```
 echo "STRINGA_COPIATA" | base64 -d
```

Rispondi: cosa ottieni? Cosa implica per un sito che usa HTTP con autenticazione Basic? Quando hai finito, ferma il server con `kill %1`.

Parte 2: HTTPS in Windows. Avvia Wireshark, visita un sito in HTTPS e applica il filtro `tls.handshake.type == 1`. Apri il pacchetto, espandi **Transport Layer Security**, poi **Handshake Protocol: Client Hello**, poi **Extension: server_name**. Annota il nome del sito. Poi applica il filtro `tls.record.content_type == 23` (Application Data) e verifica che il contenuto non sia leggibile.

## Verifica del capitolo

1. Quali sono le parti di una richiesta HTTP?
2. Perché l'autenticazione Basic su HTTP non protegge la password?
3. Cos'è l'SNI e perché è importante per chi osserva il traffico?
4. Quali informazioni restano visibili anche con HTTPS?
5. Perché un certificato inatteso emesso da un'autorità sconosciuta è un segnale d'allarme?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 9.

# Capitolo 9: Reti avanzate: subnetting, NAT,

**VPN e tunnel**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai dividere una rete in sottoreti con la notazione CIDR, capire meglio NAT e firewall con stato, e conoscere VPN e tunnel. Sono concetti che servono per leggere gli schemi di una rete aziendale e per progettare una rete sicura.

## 9.1 La notazione CIDR

Nel capitolo 2 del Libro 1 hai visto la **subnet mask**, per esempio `255.255.255.0`. Oggi la si scrive spesso in forma abbreviata, la **notazione CIDR**: l'indirizzo seguito da una barra e dal numero di bit che identificano la rete. Per esempio `192.168.1.0/24`.

Un indirizzo IPv4 ha 32 bit. Il numero dopo la barra indica quanti bit, a partire da sinistra, appartengono alla **rete**; i bit restanti identificano i **singoli dispositivi**.

- **/24** = `255.255.255.0`: 8 bit per i dispositivi, 256 indirizzi, **254 utilizzabili**;
- **/16** = `255.255.0.0`: 65.536 indirizzi;
- **/8** = `255.0.0.0`: oltre 16 milioni di indirizzi;
- **/30** = `255.255.255.252`: 4 indirizzi, 2 utilizzabili (spesso usato per i collegamenti punto-punto);
- **/32**: un solo indirizzo, cioè un singolo dispositivo.

Il numero di indirizzi di una rete è 2 elevato alla potenza (32 meno il prefisso): per un /24 è 2 alla 8, cioè 256. In ogni rete il **primo** indirizzo identifica la rete stessa e l'**ultimo** è l'indirizzo di broadcast: per questo i dispositivi utilizzabili sono due in meno.

## 9.2 Dividere una rete in sottoreti

Una rete più grande si può dividere in **sottoreti** più piccole, aumentando il prefisso. Per esempio, `192.168.10.0/24` si divide in quattro reti `/26` da 64 indirizzi ciascuna:

- `192.168.10.0/26`
- `192.168.10.64/26`
- `192.168.10.128/26`
- `192.168.10.192/26`

Perché dividere? Per **organizzare** la rete (uffici, ospiti, server, dispositivi smart) e per **sicurezza**: tra una sottorete e l'altra passa un router o un firewall, quindi puoi decidere quali comunicazioni sono ammesse. È la **segmentazione** del Libro 3.

Gli intervalli **privati** da ricordare, cioè non instradati su Internet, sono `10.0.0.0/8`, `172.16.0.0/12` e `192.168.0.0/16`. Altri indirizzi speciali sono `127.0.0.0/8` (il loopback, cioè il computer stesso) e `169.254.0.0/16` (assegnati automaticamente quando il DHCP non risponde: se li vedi, il dispositivo non ha ottenuto un indirizzo).

## 9.3 Routing statico e dinamico

I router decidono dove inviare i pacchetti guardando la **tabella di instradamento**, che hai visto con `ip route`. Le rotte possono essere:

- **statiche**: inserite a mano, semplici e prevedibili;
- **dinamiche**: apprese in automatico con protocolli di routing. All'interno di un'organizzazione si usa spesso **OSPF**, tra gli operatori di Internet **BGP**.

Un errore o un attacco al routing può deviare il traffico. Il 'dirottamento BGP' è un caso noto, in cui qualcuno annuncia per errore o per malizia di essere la strada per reti che non gli appartengono.

## 9.4 NAT e firewall con stato

Nel Libro 1 hai incontrato il **NAT**. Il tipo più comune nelle reti domestiche si chiama **PAT** (o masquerade): molti dispositivi condividono un solo indirizzo pubblico, e il router distingue le conversazioni usando le **porte**. Ricorda le risposte attraverso una **tabella di traduzione**. Si può anche fare il contrario, con il **port forwarding**: il router inoltra le connessioni in ingresso su una certa porta a un dispositivo interno. Ogni port forwarding **espone** un servizio a Internet, quindi va usato con cautela.

Un **firewall con stato** (stateful) ricorda le connessioni aperte: se un computer interno ha avviato una connessione, il firewall lascia passare le risposte, ma blocca le connessioni nuove avviate dall'esterno. Un firewall **senza stato** valuta ogni pacchetto da solo, senza ricordare nulla.

Una **DMZ** è una zona intermedia, separata dalla rete interna, dove si mettono i servizi che devono essere raggiungibili da Internet, come un server web. Se viene compromesso, l'attaccante non è automaticamente dentro la rete interna.

## 9.5 VPN e tunnel

Un **tunnel** incapsula il traffico di un protocollo dentro un altro, in modo che attraversi la rete come se fosse una linea privata. Una **VPN** (Virtual Private Network) è un tunnel **cifrato** che collega un dispositivo o una rete a un'altra.

Le tecnologie più diffuse sono:

- **IPsec**: molto usato per collegare sedi aziendali;
- **WireGuard**: moderno, semplice e veloce, di solito su UDP;
- **OpenVPN**: diffuso e flessibile.

A cosa servono: accedere a risorse interne da fuori, collegare sedi, proteggere il traffico su una rete non fidata. Cosa **non** fanno: non rendono anonimi (il fornitore della VPN vede il tuo traffico) e non proteggono da malware o phishing.

Anche **SSH** può creare tunnel. Con l'**inoltro locale** (`ssh -L`) puoi raggiungere in modo cifrato un servizio che non è esposto direttamente. Per un difensore i tunnel sono un doppio tema: li usa per proteggere, ma gli attaccanti li usano per nascondere traffico dentro canali consentiti.

## 9.6 Esercizio pratico

Il modulo `ipaddress` di Python fa i calcoli di rete per te. In Ubuntu avvia Python in modo interattivo e prova questi comandi (il simbolo `>>>` è il prompt di Python, non lo scrivi):

```
 python3
 >>> import ipaddress as i
 >>> n = i.ip_network('192.168.10.0/24')
 >>> print(n.netmask, n.num_addresses)
 >>> for s in n.subnets(new_prefix=26): print(s)
```

```
 >>> a = i.ip_address('192.168.10.70')
 >>> print(a in i.ip_network('192.168.10.64/26'))
 >>> exit()
```

Dopo il ciclo `for` premi Invio una seconda volta per eseguirlo. Prova poi a cambiare la rete e il prefisso.

Rispondi per iscritto:

1. Quanti indirizzi utilizzabili ha una rete `/26`? E una `/28`?
2. A quale sottorete `/26` appartiene l'indirizzo `192.168.10.130`?
3. Controlla la tua configurazione con `ip -br addr` (il prefisso compare dopo la barra) e in Windows con `ipconfig`: a quale prefisso corrisponde la tua subnet mask?

Infine progetta, su un foglio, la rete di una piccola casa con 3 sottoreti: computer di lavoro, dispositivi smart e ospiti. Per ciascuna scegli un intervallo `/24` dentro `192.168.0.0/16` e scrivi quali comunicazioni permetteresti tra le sottoreti.

## Verifica del capitolo

1. Cosa indica `/24` in `192.168.1.0/24`?
2. Perché in una rete `/24` gli indirizzi utilizzabili sono 254 e non 256?
3. Perché la segmentazione migliora la sicurezza?
4. Qual è la differenza tra un firewall con stato e uno senza stato?
5. Cosa fa una VPN, e cosa non fa?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 10.

# Capitolo 10: Indagare una cattura e rilevare

**anomalie**

## Obiettivo del capitolo

Alla fine di questo capitolo avrai un metodo per analizzare una cattura sconosciuta, saprai riconoscere i principali indizi di attività anomala, e saprai dove trovare catture pubbliche per esercitarti in modo lecito. Questo capitolo chiude il Libro 4 e prepara il Libro 5.

## 10.1 Il metodo: dal generale al particolare

Davanti a una cattura da migliaia di pacchetti non si parte leggendo pacchetto per pacchetto. Si procede per cerchi concentrici:

1. **Panoramica**: durata, numero di pacchetti, protocolli (Gerarchia dei protocolli).
2. **Chi parla**: conversazioni ed endpoint, cioè gli indirizzi più attivi e i volumi di dati.
3. **Cosa chiede**: nomi DNS richiesti, siti contattati (SNI), richieste HTTP.
4. **Cosa è insolito**: ciò che non rientra nel comportamento atteso.
5. **Approfondimento**: solo ora si segue un flusso specifico, pacchetto per pacchetto.
6. **Documentazione**: annotare cosa è stato trovato, con i numeri di pacchetto e i filtri usati.

## 10.2 Indizi di attività anomala

Questi sono i segnali più frequenti, ciascuno collegato a un capitolo del libro:

- **Scansione di porte**: un'origine che invia SYN a molte porte (capitolo 6).
- **ARP anomalo**: risposte non richieste o duplicati di indirizzo (capitolo 4).
- **Beaconing**: un dispositivo che contatta lo stesso indirizzo a **intervalli regolari** (per esempio ogni 60 secondi) con pacchetti piccoli. Tipico di un malware che "chiede istruzioni" al suo server di controllo. Il Grafico I/O di Wireshark lo mostra come una linea regolare.
- **Esfiltrazione di dati**: un grande volume di dati in **uscita** verso un indirizzo esterno sconosciuto, soprattutto fuori orario.
- **DNS sospetto**: sottodomini lunghi e casuali, molte richieste TXT, molti NXDOMAIN (capitolo 7).
- **Porte e protocolli inattesi**: traffico su porte insolite, per esempio HTTP su una porta alta o SSH verso l'esterno da un computer che non dovrebbe usarlo.
- **Credenziali in chiaro**: nomi utente e password in protocolli non cifrati (capitolo 8).
- **Certificati insoliti** o scaduti, o connessioni TLS verso indirizzi senza nome.

Un singolo indizio non prova nulla: un backup notturno produce molto traffico in uscita ed è normale. Serve **contesto**: sapere cosa è "normale" per quella rete e quel dispositivo.

## 10.3 Gli indicatori di compromissione

Ciò che trovi diventa un **IOC** (Indicator of Compromise): un elemento osservabile che segnala una possibile compromissione, per esempio un indirizzo IP, un nome di dominio, un hash di file o un'impronta TLS. Gli IOC si condividono tra analisti e si usano per cercare lo stesso problema in altri sistemi. Ricorda che gli indirizzi cambiano facilmente, quindi un IOC ha una **vita breve**: contano di più i **comportamenti** (come il beaconing) delle singole tracce.

## 10.4 Strumenti per andare oltre

Wireshark e `tshark` bastano per iniziare. Gli analisti usano anche:

- **Zeek**: analizza il traffico e produce log strutturati per connessioni, DNS, HTTP e certificati, facilissimi da interrogare;
- **Suricata** e **Snort**: sistemi di rilevamento delle intrusioni basati su regole;
- **NetworkMiner**: ricostruisce file e host da una cattura;
- **SIEM**: raccolgono i log di rete e di sistema per cercare correlazioni.

Li incontrerai nel libro dedicato alla difesa e al monitoraggio.

## 10.5 Dove trovare catture per esercitarsi

Per imparare a riconoscere attacchi reali devi poter analizzare catture reali, in modo lecito:

- le **catture di esempio** del progetto Wireshark (sul wiki, alla pagina "Sample Captures"): protocolli vari, ottime per capire come appare ciascuno;
- il sito **malware-traffic-analysis.net** e le raccolte di **Netresec**: catture di traffico reale di infezioni, con esercizi e soluzioni;
- le piattaforme di laboratorio, come **TryHackMe** e **CyberDefenders**, che hanno percorsi guidati su Wireshark e analisi del traffico. Condizioni e parti gratuite cambiano, quindi controlla.

Un'avvertenza: le catture di traffico malevolo sono sicure da **guardare** in Wireshark, ma i file compressi scaricati possono contenere campioni reali di malware. Non estrarre né eseguire **mai** file trovati in una cattura, e lavora preferibilmente dentro una macchina virtuale.

## 10.6 Esercizio pratico

Crea una cattura "pulita" del tuo normale uso, poi analizzala con il metodo. Usa due finestre di Ubuntu. Nella prima:

```
 cd ~/laboratorio
 sudo tcpdump -i eth0 -n -Z "$USER" -w lab.pcap
```

Nella seconda genera traffico variato:

```
 for s in www.wikipedia.org www.example.com www.debian.org; do
   curl -s -o /dev/null https://$s
   dig +short $s > /dev/null
 done
 ping -c 3 8.8.8.8
```

Torna alla prima finestra e ferma con **Ctrl+C**. Poi applica il metodo con `tshark`:

```
 tshark -r lab.pcap -q -z io,phs
 tshark -r lab.pcap -q -z conv,tcp
 tshark -r lab.pcap -Y "dns.flags.response == 0" \
   -T fields -e dns.qry.name | sort | uniq -c | sort -nr
 tshark -r lab.pcap -Y "tls.handshake.type == 1" \
   -T fields -e tls.handshake.extensions_server_name | sort | uniq -c
```

Se un nome di campo dà errore, la versione di `tshark` potrebbe usare un nome diverso: cerca con `tshark -G fields | grep server_name`.

Compila poi un breve rapporto di indagine, di cinque righe:

1. **Durata** e numero di pacchetti della cattura.
2. I **tre protocolli** principali.
3. Gli **indirizzi** con cui hai comunicato di più.
4. I **nomi** dei siti contattati.
5. **Cosa è normale** e cosa, se c'è, ti sembra insolito. Spiega perché.

Per una sfida in più, scarica da wiki.wireshark.org una cattura di esempio (per esempio una con il protocollo DNS o HTTP) e applica lo stesso metodo senza conoscere in anticipo il contenuto.

## Verifica del capitolo

1. Perché si parte dalla panoramica e non dal primo pacchetto?
2. Cosa si intende per beaconing, e come si riconosce?
3. Cos'è un IOC, e perché ha una vita breve?
4. Perché un grande volume di dati in uscita non è sempre un segno di attacco?
5. Perché non bisogna mai eseguire i file trovati in una cattura di malware?

## Conclusione del Libro 4

Con questo capitolo hai completato l'analisi del traffico e le reti avanzate: strumenti di cattura, livello 2 e ARP, IP e ICMP, TCP e scansioni, DNS e DHCP, HTTP e TLS, subnetting, VPN e un metodo per indagare. Ora sai leggere ciò che gli attaccanti e le applicazioni lasciano sul filo, e questo ti permetterà di capire molto meglio gli attacchi che studierai.

Il passo successivo è il Libro 5, **Sicurezza delle applicazioni web**: partirai dal traffico HTTP che hai appena imparato a leggere per studiare le vulnerabilità più comuni dei siti, come l'injection e il cross-site scripting, sempre in laboratori sicuri e autorizzati.
