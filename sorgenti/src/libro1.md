# Capitolo 1: Cos'è una rete

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa significa "rete", quali dispositivi la compongono e come un computer di casa si collega a Internet. Non serve nessuna conoscenza tecnica preliminare.

## 1.1 Una rete, spiegata con un esempio

Immagina il tuo appartamento. In cucina c'è il frigorifero, in salotto la TV, in camera il portatile, e probabilmente anche il telefono gira per casa con te. Ognuno di questi dispositivi vuole poter parlare con gli altri e con il mondo esterno: la TV deve ricevere i film dal servizio streaming, il telefono deve mandare un messaggio a un amico, il portatile deve scaricare un aggiornamento.

Una **rete** è l'insieme dei dispositivi collegati tra loro in modo da poter scambiare informazioni. Il requisito fondamentale è questo: se due dispositivi sono in rete, possono inviarsi dati.

Pensa a una rete come a un sistema postale. Le lettere sono i dati, gli indirizzi sulle buste permettono di recapitarle, e i portalettere sono i dispositivi che le trasportano.

## 1.2 La rete locale

La **rete locale**, in inglese LAN (Local Area Network), è la rete che collega i dispositivi di un ambiente limitato, come la tua casa o un ufficio. Nella maggior parte delle abitazioni è composta da:

- il **router**, il dispositivo che collega la rete domestica al resto del mondo;
- i **dispositivi finali**, cioè computer, telefoni, TV e stampanti;
- il collegamento tra i due, via cavo Ethernet o via Wi-Fi.

Il router è il punto d'incontro. Tutti i dispositivi di casa passano da lui per uscire verso Internet.

## 1.3 Internet: una rete di reti

Internet non è un'unica rete gestita da un'unica organizzazione. È una **rete di reti**: migliaia di reti locali, aziendali, universitarie e dei fornitori di servizi, collegate tra loro. Il router di casa tua è collegato alla rete del tuo operatore (in Italia, per esempio, TIM, Vodafone, Fastweb o simili), che a sua volta è collegata ad altre reti, fino ai server dei siti che visiti.

Quando apri un sito, il percorso è questo: il tuo dispositivo invia una richiesta al router, il router la inoltra all'operatore, e la richiesta attraversa più reti fino a raggiungere il server giusto. La risposta torna indietro seguendo un percorso simile.

## 1.4 Indirizzo IP: il numero del dispositivo

Per recapitare un dato serve un indirizzo. Ogni dispositivo connesso a una rete ha un **indirizzo IP**, una sequenza di numeri come `192.168.1.10`. È come l'indirizzo di casa su una busta: senza di esso il dato non sa dove andare.

Nella tua rete domestica, il router assegna a ogni dispositivo un indirizzo locale. Questi indirizzi, che iniziano spesso con `192.168.`, valgono solo all'interno della casa. Verso Internet, invece, il router usa un solo indirizzo pubblico, assegnato dall'operatore.

## 1.5 Esercizio pratico

Sul tuo computer Windows, apri il **Prompt dei comandi** (cerca "cmd" nel menu Start) e digita:

```
ipconfig
```

Cerca la riga **Indirizzo IPv4** nella sezione della tua connessione attiva, di solito Wi-Fi o Ethernet. Annota il numero.

Poi digita:

```
ping 8.8.8.8
```

Il comando invia piccoli messaggi a un server di Google. Se ricevi le risposte, con un tempo in millisecondi, significa che la tua rete locale è collegata a Internet.

Infine prova a rispondere a queste domande, scrivendole su un foglio:

1. Qual è il tuo indirizzo IPv4 locale?
2. Il comando `ping` ha ricevuto risposta? Quanti millisecondi ha impiegato?
3. Quali dispositivi di casa potresti vedere nella stessa rete?

## Verifica del capitolo

1. Con parole tue, cos'è una rete?
2. Qual è la differenza tra una rete locale (LAN) e Internet?
3. Perché Internet è definita "una rete di reti"?
4. A cosa serve un indirizzo IP?
5. Quale dispositivo fa da punto d'incontro tra la rete di casa e il resto del mondo?

Le risposte sono nel testo. Quando le hai scritte, puoi mandarmele e ti dirò se sono corrette o cosa rivedere, prima di passare al capitolo 2.

# Capitolo 2: Indirizzi IP

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa è un indirizzo IP, come sono fatti gli indirizzi IPv4 e IPv6, quali sono quelli privati e quelli pubblici, e come leggerli sul tuo computer.

## 2.1 Ripasso: perché servono gli indirizzi

Nel capitolo 1 abbiamo visto che ogni dispositivo in rete ha un indirizzo IP, come l'indirizzo di casa su una busta. Senza di esso, un dato non saprebbe dove andare. Ora vediamo com'è fatto questo indirizzo.

## 2.2 IPv4: il formato classico

Un **indirizzo IPv4** è composto da quattro numeri separati da punti, come `192.168.1.10`. Ogni numero va da 0 a 255. Questo significa che ogni parte è un byte, cioè otto bit.

Pensa all'indirizzo come a un percorso in quattro tappe: paese, regione, città, via. Non serve capire la matematica dei bit per usarlo: basta sapere che ogni numero è un tassello dell'indirizzo completo.

Gli indirizzi IPv4 sono circa 4 miliardi in totale. Sembrano tanti, ma i dispositivi nel mondo sono molti di più. Per questo esiste anche IPv6.

## 2.3 IPv6: il formato nuovo

Un **indirizzo IPv6** è molto più lungo e usa lettere oltre ai numeri, come `2001:0db8:85a3:0000:0000:8a2e:0370:7334`. È diviso in otto gruppi di quattro caratteri esadecimali, separati dai due punti.

IPv6 esiste perché gli indirizzi IPv4 si stanno esaurendo. Il suo numero di indirizzi è talmente grande che, in pratica, ogni dispositivo potrebbe averne uno proprio. Molti operatori italiani offrono già IPv6, ma nelle reti domestiche IPv4 è ancora il formato più comune.

## 2.4 Indirizzi privati e pubblici

Non tutti gli indirizzi IP funzionano allo stesso modo. Ci sono due categorie principali.

Gli **indirizzi privati** sono usati dentro le reti locali, come quella di casa tua. Non sono visibili direttamente su Internet e possono essere riutilizzati da milioni di reti diverse. I più comuni iniziano con:

- `192.168.x.x`, il più usato nelle case;
- `10.x.x.x`, usato spesso in reti aziendali;
- `172.16.x.x` fino a `172.31.x.x`, meno frequente.

Gli **indirizzi pubblici** sono univoci in tutto il mondo e permettono di raggiungere un dispositivo da Internet. Il tuo router ha un indirizzo pubblico, assegnato dall'operatore, che usa per comunicare con l'esterno.

Quindi il tuo computer di casa ha un indirizzo privato (per esempio `192.168.1.10`), mentre il router è l'unico che si presenta al mondo con l'indirizzo pubblico. Questo meccanismo si chiama NAT, e lo vedremo meglio nel capitolo 8.

## 2.5 Indirizzo di rete, gateway e maschera

Quando guardi la configurazione di rete, incontri anche altri tre valori.

- **Subnet mask** (maschera di sottorete), come `255.255.255.0`: indica quale parte dell'indirizzo identifica la rete e quale identifica il singolo dispositivo. Non devi calcolarla ora.
- **Gateway predefinito**: l'indirizzo del router. È il "cancello" da cui escono i dati destinati a Internet.
- **Server DNS**: l'indirizzo dei server che traducono i nomi dei siti in indirizzi IP. Lo vedremo nel capitolo 5.

## 2.6 Esercizio pratico

Apri il **Prompt dei comandi** e digita:

```
ipconfig /all
```

Il comando mostra molte informazioni sulla tua connessione. Cerca e annota:

1. l'**Indirizzo IPv4** del tuo computer;
2. la **Subnet mask**;
3. il **Gateway predefinito**;
4. i **Server DNS**.

Poi confronta il tuo indirizzo IPv4 con quello del router, che è il gateway. Scrivi se i primi tre numeri sono uguali. Di solito lo sono, perché i dispositivi della stessa rete condividono la stessa "via".

Infine, per vedere l'indirizzo pubblico che il mondo vede, apri il browser e cerca "qual è il mio indirizzo IP". Confrontalo con l'indirizzo IPv4 che hai trovato con `ipconfig`: sono diversi, ed è proprio il meccanismo di cui parlavamo.

## Verifica del capitolo

1. Quanti numeri compongono un indirizzo IPv4 e quale valore massimo può avere ciascuno?
2. Perché esiste IPv6?
3. Qual è la differenza tra un indirizzo privato e uno pubblico?
4. Quale valore, nella configurazione di rete, indica l'indirizzo del router?
5. Perché il tuo indirizzo IPv4 locale è diverso dall'indirizzo che vedi su un sito che mostra il tuo IP?

Quando hai risposto, mandami le risposte e ti dirò cosa rivedere, prima di passare al capitolo 3.

# Capitolo 3: Il modello OSI e il modello TCP/IP

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa sono i modelli OSI e TCP/IP, perché si dividono in livelli, e come si può immaginare la trasmissione di un dato come una spedizione di pacchi.

## 3.1 Perché dividere la rete in livelli

Quando invii un messaggio o apri un sito, succedono molte cose contemporaneamente: il dato va trasformato in segnali elettrici o onde radio, deve trovare la strada giusta, deve arrivare integro, e deve essere letto dall'applicazione giusta. Gestire tutto in un unico blocco sarebbe complicato.

Per questo la rete è divisa in **livelli**. Ogni livello si occupa di un compito preciso e parla solo con il livello equivalente dell'altro dispositivo. È come una spedizione: chi scrive la lettera non si preoccupa dei camion, e chi guida il camion non legge la lettera.

## 3.2 Il modello OSI

Il **modello OSI** (Open Systems Interconnection) è uno schema teorico, creato per descrivere come dovrebbero funzionare le reti. Ha sette livelli, che si numerano dal basso verso l'alto:

1. **Fisico**: cavi, segnali elettrici, onde radio. È il "come" viaggiano i bit.
2. **Collegamento dati**: collega dispositivi vicini, come nella rete locale. Qui si trovano gli indirizzi MAC e gli switch.
3. **Rete**: sceglie il percorso tra due dispositivi anche se sono lontani. Qui opera l'IP e lavorano i router.
4. **Trasporto**: garantisce che i dati arrivino, in ordine e completi, o accetta di inviarli più in fretta senza garanzie. Qui ci sono TCP e UDP.
5. **Sessione**: apre, mantiene e chiude le connessioni tra applicazioni.
6. **Presentazione**: traduce i dati in un formato comprensibile, come la cifratura o la compressione.
7. **Applicazione**: il livello con cui interagisci davvero, come il browser, la posta o le app.

Un trucco per ricordarli, dal livello 7 al livello 1, è la frase inglese **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing (Applicazione, Presentazione, Sessione, Trasporto, Network cioè Rete, Data link cioè Collegamento dati, Physical cioè Fisico). Se preferisci l'italiano, inventane una tua con le iniziali A, P, S, T, R, C, F.

## 3.3 Il modello TCP/IP

Il **modello TCP/IP** è quello realmente usato su Internet. È più semplice, con quattro livelli:

1. **Accesso alla rete**: corrisponde al livello fisico e a quello di collegamento dati del modello OSI.
2. **Internet**: corrisponde al livello di rete. Qui si usa l'indirizzo IP.
3. **Trasporto**: corrisponde al livello di trasporto, con TCP e UDP.
4. **Applicazione**: unisce i livelli di sessione, presentazione e applicazione dell'OSI. Qui lavorano protocolli come HTTP, per i siti web, e DNS.

In pratica, il modello OSI serve a capire e studiare la rete, mentre il TCP/IP descrive ciò che accade davvero.

## 3.4 Un'analogia: la spedizione di un pacco

Immagina di spedire un libro a un amico in un'altra città:

- Scrivi il messaggio e lo metti nel pacco. Questo è il **livello applicazione**: il contenuto vero.
- Il corriere sigilla il pacco e lo etichetta con il mittente e il destinatario. Questo è il **livello di trasporto**: garantisce che il pacco arrivi e indica a quale persona è destinato.
- Il pacco viene affidato a un centro smistamento che decide la strada migliore. Questo è il **livello di rete**: il percorso, l'indirizzo IP.
- Il camion, il treno o l'aereo trasportano il pacco da una tappa all'altra. Questo è il **livello di collegamento e fisico**.

Ogni passaggio aggiunge informazioni, come le etichette sul pacco. Quando il pacco arriva, ogni livello le legge e le toglie, fino a far arrivare il messaggio all'applicazione giusta. Questo processo si chiama **incapsulamento** e **decapsulamento**.

## 3.5 Esercizio pratico

Apri il **Prompt dei comandi** e digita:

```
tracert 8.8.8.8
```

Il comando mostra i router attraversati per raggiungere il server di Google. Ogni riga è una "tappa" della spedizione, cioè un passaggio nel livello di rete.

Conta quante tappe vedi e scrivi il numero. Poi scegli la prima riga e la seconda, e chiediti: quale indirizzo IP appartiene alla tua rete di casa, e quale a un router dell'operatore?

Infine, apri un browser e digita un indirizzo come `http://example.com`. Pensa a quali livelli del modello TCP/IP entrano in gioco, dalla richiesta del browser fino alla risposta.

## Verifica del capitolo

1. Perché la rete è divisa in livelli?
2. Quanti livelli ha il modello OSI e quanti il TCP/IP?
3. In quale livello lavora l'indirizzo IP?
4. Qual è la differenza tra TCP e UDP, a livello di trasporto, con un'immagine della vita quotidiana?
5. Usando l'analogia del pacco, cosa rappresenta l'incapsulamento?

Quando hai risposto, mandami le tue risposte e ti dirò cosa rivedere, prima di passare al capitolo 4.

# Capitolo 4: Ethernet e Wi-Fi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come i dispositivi si collegano nella rete locale, cosa sono l'indirizzo MAC e lo switch, e quali differenze ci sono tra Ethernet e Wi-Fi.

## 4.1 Il collegamento nella rete locale

Nel capitolo 3 abbiamo visto che il livello di collegamento dati si occupa di far comunicare dispositivi vicini, cioè quelli della stessa rete locale. Un dispositivo può farlo in due modi: con un cavo, usando la tecnologia **Ethernet**, oppure senza fili, usando il **Wi-Fi**.

Entrambe le tecnologie servono allo stesso scopo: portare i dati da un dispositivo all'altro nella stessa rete. Cambia solo il mezzo di trasmissione, cioè il modo in cui il segnale viaggia.

## 4.2 Ethernet: la connessione con il cavo

Ethernet usa cavi, di solito a doppino intrecciato, con connettori chiamati **RJ45**, simili a quelli del telefono ma più grandi. Il cavo è più stabile e veloce del Wi-Fi e subisce meno interferenze.

Le categorie di cavo più comuni sono:

- **Cat5e**: adatto a velocità fino a 1 Gbps, molto diffuso;
- **Cat6**: più performante, utile per reti veloci e distanze maggiori;
- **Cat6a** e successive: per usi professionali o velocità molto elevate.

Per la maggior parte delle case, un cavo Cat5e o Cat6 basta e avanza.

## 4.3 Wi-Fi: la connessione senza fili

Il Wi-Fi trasmette i dati tramite onde radio. Il dispositivo si collega a un **access point**, spesso integrato nel router di casa, che fa da ponte tra l'aria e il cavo.

Il Wi-Fi è molto comodo perché permette di muoversi per casa con il telefono o il portatile. Però il segnale può essere disturbato da muri, elettrodomestici e altre reti vicine, quindi la velocità reale può essere inferiore a quella dichiarata.

Le bande più usate sono due:

- **2,4 GHz**: copre distanze maggiori e attraversa meglio i muri, ma è più lenta e più affollata;
- **5 GHz**: più veloce, ma con un raggio d'azione più corto.

Alcuni router moderni usano anche la banda **6 GHz**, più recente e meno affollata.

## 4.4 L'indirizzo MAC

Ogni scheda di rete, sia Ethernet sia Wi-Fi, ha un **indirizzo MAC**, un identificativo fisico assegnato dal produttore. È formato da sei gruppi di due caratteri esadecimali separati da trattini o due punti, come `A4-5E-60-C3-1B-7F`.

Il MAC è diverso dall'indirizzo IP. Il MAC identifica la scheda di rete e viene usato per comunicare all'interno della rete locale. L'IP, invece, indica la destinazione finale del dato, anche se si trova lontano. Nel capitolo 3 abbiamo visto che l'IP lavora al livello di rete, mentre il MAC lavora al livello di collegamento.

## 4.5 Lo switch

Lo **switch** è il dispositivo che collega più computer della rete locale tramite cavi Ethernet. Guarda l'indirizzo MAC di destinazione di ogni messaggio e lo invia solo alla porta giusta, invece di mandarlo a tutte. Questo rende la rete più efficiente e più sicura.

Nelle case lo switch spesso è già integrato nel router, quindi non lo vedi come apparecchio separato, ma le quattro porte gialle o nere sul retro del router fanno proprio questo lavoro.

## 4.6 Esercizio pratico

Apri il **Prompt dei comandi** e digita:

```
ipconfig /all
```

Cerca la riga **Indirizzo fisico** nella sezione della tua connessione attiva. È il tuo indirizzo MAC. Annotalo.

Poi digita:

```
netsh wlan show interfaces
```

Se sei collegato al Wi-Fi, il comando mostra informazioni come il nome della rete, il tipo di sicurezza, la velocità di collegamento e il canale. Annota la velocità e il tipo di autenticazione.

Infine digita:

```
arp -a
```

Il comando mostra la tabella ARP, cioè la corrispondenza tra indirizzi IP e indirizzi MAC dei dispositivi che il tuo computer ha contattato di recente. Dovresti vedere il router, identificato dal suo gateway, e forse altri dispositivi di casa. Conta quanti ne trovi.

## Verifica del capitolo

1. Qual è la differenza principale tra Ethernet e Wi-Fi?
2. Cos'è l'indirizzo MAC e chi lo assegna?
3. In cosa si distingue un indirizzo MAC da un indirizzo IP?
4. Perché lo switch invia i messaggi solo alla porta giusta?
5. Perché un cavo Ethernet può dare una connessione più stabile del Wi-Fi?

Quando hai risposto, mandami le tue risposte e ti dirò cosa rivedere, prima di passare al capitolo 5.


# Capitolo 5: DNS

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è il DNS, come un nome di sito si trasforma in un indirizzo IP, cosa succede quando digiti un indirizzo nel browser, e come verificare la risoluzione dei nomi dal tuo computer.

## 5.1 Il problema: ricordare i numeri

Nel capitolo 2 abbiamo visto che ogni dispositivo ha un indirizzo IP, come `93.184.216.34`. Ricordare numeri del genere per tutti i siti che visitiamo sarebbe impossibile. Per questo usiamo nomi come `google.com` o `wikipedia.org`.

Il problema è che le reti non capiscono i nomi: capiscono solo gli indirizzi IP. Serve quindi un sistema che traduca il nome nel numero corrispondente. Questo sistema è il **DNS**, Domain Name System.

## 5.2 Un'analogia: la rubrica del telefono

Il DNS funziona come una rubrica del telefono. Tu cerchi "Mario Rossi" e la rubrica ti restituisce il numero da chiamare. Non devi memorizzare il numero, e se il numero di Mario cambia, la rubrica viene aggiornata senza che tu debba fare nulla.

Allo stesso modo, il DNS associa un nome di dominio a un indirizzo IP. Se un sito cambia server, il suo nome resta lo stesso e cambia solo la corrispondenza.

## 5.3 La struttura di un nome di dominio

Un nome di dominio si legge da destra verso sinistra, un po' come un indirizzo postale al contrario. Prendiamo `www.example.com`:

- **.com**: il dominio di primo livello (TLD), cioè la categoria generale. Altri esempi sono `.it`, `.org`, `.net`.
- **example**: il nome del dominio, scelto da chi registra il sito.
- **www**: un sottodominio, spesso usato per indicare la parte web del sito. Non è obbligatorio.

## 5.4 Come avviene la risoluzione

Quando digiti un indirizzo nel browser, il tuo computer cerca prima nella propria cache, cioè una memoria temporanea con le risoluzioni recenti. Se non trova nulla, interroga il **server DNS** configurato sulla tua rete, di solito quello dell'operatore o quello del router.

Il server DNS, se non conosce la risposta, la chiede a sua volta a server più in alto nella gerarchia: i server **root**, poi quelli del dominio di primo livello (per esempio `.com`), e infine quelli autoritativi del sito. Quando ottiene l'indirizzo IP, lo restituisce al tuo computer, che può quindi aprire la connessione.

In pratica, tutto questo avviene in pochi millisecondi. Spesso la risposta arriva già dalla cache, quindi non deve fare l'intero percorso.

## 5.5 Tipi di record DNS

Il DNS contiene diversi tipi di informazioni, chiamati **record**. Quelli che incontrerai più spesso sono:

- **A**: associa un nome a un indirizzo IPv4;
- **AAAA**: associa un nome a un indirizzo IPv6;
- **CNAME**: crea un alias, cioè fa puntare un nome a un altro nome;
- **MX**: indica il server che riceve la posta elettronica del dominio.

## 5.6 Esercizio pratico

Apri il **Prompt dei comandi** e digita:

```
nslookup www.wikipedia.org
```

Il comando mostra il server DNS che ha risposto e l'indirizzo IP associato al sito. Annota entrambi.

Poi prova con un altro sito, per esempio:

```
nslookup www.unito.it
```

Confronta i risultati. Noti differenze nel server DNS che risponde? Noti più indirizzi IP per lo stesso sito?

Infine digita:

```
ipconfig /displaydns
```

Il comando mostra la cache DNS del tuo computer, cioè le risoluzioni recenti. Cerca uno dei siti che hai appena consultato e verifica che sia presente.

## Verifica del capitolo

1. Perché il DNS è necessario?
2. Con l'analogia della rubrica, cosa rappresenta il server DNS?
3. Nel nome `www.example.com`, qual è il dominio di primo livello?
4. Cosa succede quando il tuo computer ha già la risoluzione in cache?
5. Quale tipo di record DNS associa un nome a un indirizzo IPv4?

Quando hai risposto, mandami le tue risposte e ti dirò cosa rivedere, prima di passare al capitolo 6.

# Capitolo 6: TCP e UDP

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa sono TCP e UDP, quali sono le differenze tra i due protocolli di trasporto, quando conviene usare l'uno o l'altro, e come vedere le connessioni attive sul tuo computer.

## 6.1 Il livello di trasporto

Nel capitolo 3 abbiamo visto che il livello di trasporto si occupa di consegnare i dati all'applicazione giusta. Il livello di rete, con l'indirizzo IP, porta il pacco fino al computer di destinazione. Ma sul computer ci sono molte applicazioni in esecuzione contemporaneamente: il browser, la posta, un gioco, un'app di messaggistica. Il livello di trasporto decide a quale di queste deve arrivare ogni dato.

Lo fa con le **porte**, che approfondiremo nel capitolo 7. Per ora basta sapere che i due protocolli di trasporto più importanti sono **TCP** e **UDP**.

## 6.2 TCP: consegna affidabile

**TCP** (Transmission Control Protocol) è il protocollo che garantisce la consegna dei dati. Prima di inviare informazioni, stabilisce una connessione con il destinatario, tramite una procedura chiamata **three-way handshake**: il mittente chiede di connettersi, il destinatario conferma, e il mittente conferma a sua volta.

Durante la comunicazione, TCP controlla che ogni pezzo di dati arrivi, lo riordina se arriva fuori sequenza e richiede di rispedire ciò che manca. Se qualcosa si perde, lo ritrasmette.

Un'analogia: TCP è come una raccomandata con ricevuta di ritorno. Sai che è arrivata, e se qualche pagina si perde, il postino la rispedisce.

TCP è usato per le attività in cui ogni dato conta: navigazione web (HTTP e HTTPS), posta elettronica, trasferimento di file, accesso remoto come SSH.

## 6.3 UDP: consegna veloce

**UDP** (User Datagram Protocol) fa molto meno. Invia i dati senza stabilire una connessione preliminare e senza verificare che arrivino. Non riordina i pacchetti e non li ritrasmette.

Un'analogia: UDP è come lanciare un volantino dalla finestra. Non sai se arriverà a tutti, ma è immediato e non richiede attese.

UDP è preferibile quando la velocità conta più della precisione assoluta: streaming video e audio, videochiamate, giochi online, e le richieste DNS che abbiamo visto nel capitolo 5. In una videochiamata, ad esempio, è meglio perdere un frammento di immagine che aspettare che venga ritrasmesso, perché la conversazione diventerebbe innaturale.

## 6.4 Confronto

Puoi riassumere le differenze così:

- **TCP** è orientato alla connessione, affidabile, ordinato e più lento a causa dei controlli.
- **UDP** è senza connessione, non garantisce la consegna, non riordina i dati e risulta più veloce e leggero.

Nessuno dei due è migliore in assoluto. La scelta dipende da ciò che l'applicazione deve fare.

## 6.5 Esercizio pratico

Apri il **Prompt dei comandi** e digita:

```
netstat -an
```

Il comando mostra le connessioni attive e le porte in ascolto sul tuo computer. Nella colonna **Proto** vedrai `TCP` o `UDP`. Nella colonna **Stato** le connessioni TCP mostrano valori come `ESTABLISHED`, cioè connessioni attive, o `LISTENING`, cioè porte in attesa di richieste.

Conta quante connessioni TCP e quante UDP trovi. Noterai che la maggior parte sono TCP, perché la navigazione e le app usano prevalentemente questo protocollo.

Infine, apri un browser e visita un sito. Poi esegui di nuovo `netstat -an` e cerca una connessione `ESTABLISHED` verso un indirizzo esterno: è la connessione che il browser ha aperto con il server del sito.

## Verifica del capitolo

1. Qual è la funzione principale del livello di trasporto?
2. Cosa fa il three-way handshake di TCP?
3. Perché la navigazione web usa TCP e non UDP?
4. In quale situazione è preferibile UDP a TCP? Fai un esempio.
5. Nell'output di `netstat`, cosa indica lo stato `ESTABLISHED`?

Quando hai risposto, mandami le tue risposte e ti dirò cosa rivedere, prima di passare al capitolo 7.

# Capitolo 7: Porte e servizi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa sono le porte di rete, perché un computer ne ha migliaia, quali sono le porte più comuni dei servizi che usi ogni giorno, e come capire quali porte sono aperte sul tuo computer.

## 7.1 Un indirizzo non basta

Nel capitolo 2 abbiamo visto che l'indirizzo IP identifica il dispositivo. Ma sul tuo computer girano contemporaneamente il browser, la posta, un'app di messaggistica, magari un servizio di aggiornamento. Quando arriva un dato, il computer deve sapere a quale applicazione destinarlo.

Qui entrano in gioco le **porte**. Se l'indirizzo IP è l'indirizzo di un palazzo, la porta è il numero dell'appartamento. Il postino consegna la lettera al palazzo, poi al piano e all'interno giusto.

## 7.2 Come sono fatte

Una porta è un numero da 0 a 65535. Ogni applicazione che ascolta o si connette usa una porta specifica. Insieme all'indirizzo IP e al protocollo TCP o UDP, la porta identifica in modo univoco una connessione.

Le porte si dividono in tre gruppi:

- **Porte well-known** (0-1023): riservate ai servizi più comuni, come il web o la posta. Di solito servono privilegi amministrativi per usarle come server.
- **Porte registrate** (1024-49151): assegnate a servizi e applicazioni specifiche, anche se meno standard.
- **Porte dinamiche o private** (49152-65535): usate temporaneamente dal tuo computer quando si connette a un server. Ogni volta che apri un sito, il browser sceglie una di queste porte come sorgente.

## 7.3 Le porte più comuni

Alcune porte ricorrono spesso e vale la pena conoscerle:

- **21 (FTP)**: trasferimento di file. Oggi è poco sicuro e spesso sostituito da SFTP.
- **22 (SSH)**: accesso remoto sicuro a un altro computer o server.
- **25 (SMTP)**: invio di posta elettronica tra server.
- **53 (DNS)**: risoluzione dei nomi, come abbiamo visto nel capitolo 5. Usa sia UDP sia TCP.
- **80 (HTTP)**: navigazione web non cifrata.
- **443 (HTTPS)**: navigazione web cifrata, quella che usi per quasi tutti i siti.
- **3389 (RDP)**: desktop remoto di Windows. È spesso un obiettivo di attacchi se esposto su Internet, quindi va usato con cautela.

## 7.4 Porta aperta non vuol dire sempre pericolo

Una porta in ascolto significa che un programma è pronto a ricevere richieste su quella porta. Non è di per sé un problema, perché è normale che molti servizi restino in attesa. Diventa un rischio quando un servizio non necessario è esposto a Internet, o quando il software non è aggiornato.

Il principio generale è semplice: tieni aperte solo le porte che ti servono, e aggiorna i programmi che le usano.

## 7.5 Esercizio pratico

Apri il **Prompt dei comandi** come amministratore (clic destro su "Prompt dei comandi" e poi "Esegui come amministratore") e digita:

```
netstat -ano | findstr LISTENING
```

Il comando mostra le porte in ascolto sul tuo computer, con il PID del processo che le usa. Annota alcune porte che vedi, per esempio quelle sotto 1024.

Per capire quale programma corrisponde a un PID, digita:

```
tasklist | findstr <PID>
```

Sostituisci `<PID>` con il numero che hai annotato. Ti dirà il nome del programma. Se non riconosci un programma, non chiudere nulla a caso: cercalo prima online.

Infine, verifica se il tuo computer risponde sulla porta 443 di un sito. Questo comando funziona solo in **PowerShell**, non nel Prompt dei comandi: cerca "PowerShell" nel menu Start, aprilo e digita:

```
Test-NetConnection -ComputerName www.wikipedia.org -Port 443
```

Il risultato `TcpTestSucceeded: True` indica che la connessione HTTPS è riuscita.

## Verifica del capitolo

1. Perché un computer ha bisogno delle porte, oltre all'indirizzo IP?
2. Quale intervallo di numeri corrisponde alle porte well-known?
3. Qual è la porta standard per la navigazione web cifrata?
4. Perché una porta aperta può diventare un rischio?
5. Cosa significa l'output `TcpTestSucceeded: True`?

Quando hai risposto, mandami le tue risposte e ti dirò cosa rivedere, prima di passare al capitolo 8.

# Capitolo 8: Router, switch e gateway

## Obiettivo del capitolo

Alla fine di questo capitolo saprai distinguere router, switch e gateway, capire come si collegano nella rete domestica, conoscere le impostazioni essenziali del router, e sapere come verificare la configurazione dal tuo computer.

## 8.1 Tre dispositivi, tre compiti

Nei capitoli precedenti abbiamo incontrato questi apparecchi senza definirli con precisione. Facciamo ordine.

- **Switch**: collega più dispositivi nella stessa rete locale e inoltra i dati in base all'indirizzo MAC, come abbiamo visto nel capitolo 4.
- **Router**: collega reti diverse, per esempio la rete di casa e quella dell'operatore. Decide la strada da percorrere in base all'indirizzo IP di destinazione.
- **Gateway**: non è un apparecchio specifico, ma un ruolo. È il punto di uscita verso un'altra rete. Nella tua configurazione, il gateway è l'indirizzo IP del router, che hai visto nel capitolo 2.

Un'analogia: lo switch è il corridoio di un condominio, che collega le stanze di un piano. Il router è il portone che ti porta in strada e verso le altre vie della città. Il gateway è il punto esatto da cui si esce.

## 8.2 Il router di casa: in realtà è un dispositivo multiplo

Il router che l'operatore ti ha fornito, spesso chiamato "modem" o "box", è in realtà quattro dispositivi in uno:

1. un **modem**, che converte il segnale della linea (fibra, ADSL, VDSL) in dati digitali;
2. un **router**, che instrada il traffico tra la rete di casa e Internet;
3. uno **switch**, di solito con quattro porte Ethernet;
4. un **access point** Wi-Fi.

Per questo, sul retro del dispositivo, trovi una porta per il cavo della linea e alcune porte Ethernet per i dispositivi con cavo.

## 8.3 Il NAT: come molti dispositivi condividono un indirizzo

Nel capitolo 2 abbiamo detto che il router ha un solo indirizzo pubblico, mentre i dispositivi di casa hanno indirizzi privati. Il meccanismo che permette questa condivisione si chiama **NAT** (Network Address Translation).

Quando il tuo computer invia una richiesta, il router sostituisce il suo indirizzo privato con il proprio indirizzo pubblico e annota a quale dispositivo appartiene quella richiesta. Quando arriva la risposta, la inoltra al computer giusto. È come un centralinista che smista le chiamate verso gli interni.

Il NAT aggiunge anche un certo livello di protezione, perché dall'esterno non si vedono direttamente i dispositivi di casa, ma non va confuso con un firewall completo.

## 8.4 Impostazioni essenziali del router

Ogni router ha una pagina di configurazione, accessibile da browser all'indirizzo del gateway, di solito `192.168.1.1` o `192.168.0.1`. Le impostazioni più importanti sono:

- **Password dell'amministratore**: va cambiata rispetto a quella predefinita, che spesso è stampata sull'etichetta del router.
- **Nome e password della rete Wi-Fi**: usa una password lunga e unica.
- **Cifratura del Wi-Fi**: scegli WPA2 o, se disponibile, WPA3. Evita WEP, che è obsoleto e insicuro.
- **Aggiornamenti firmware**: il router deve essere aggiornato, come qualsiasi altro dispositivo.
- **Servizi remoti**: se non ti servono, disattiva l'accesso amministrativo da Internet.

Non ti consiglio di modificare impostazioni avanzate se non sai cosa fanno. Cambiare solo quelle sopra è già un passo importante.

## 8.5 Esercizio pratico

Apri il **Prompt dei comandi** e digita:

```
ipconfig
```

Individua l'indirizzo del **Gateway predefinito**. È l'indirizzo del tuo router. Annotalo.

Poi digita:

```
route print
```

Cerca la riga con destinazione `0.0.0.0` e maschera `0.0.0.0`: è la **rotta predefinita**, cioè la strada che il tuo computer usa per tutto il traffico verso Internet. La colonna **Gateway di rete** deve coincidere con quello che hai annotato.

Infine, apri il browser e digita l'indirizzo del gateway, per esempio `http://192.168.1.1`. Se si apre la pagina di login del router, puoi esplorarla. Non modificare nulla per ora: osserva solo le sezioni che trovi, come "Rete" o "Wi-Fi", e annota quali informazioni vedi.

## Verifica del capitolo

1. Qual è la differenza tra switch e router?
2. Cos'è il gateway, e perché è l'indirizzo del router nella tua configurazione?
3. Quali tre dispositivi sono integrati nel router fornito dall'operatore?
4. Cosa fa il NAT quando un computer di casa invia una richiesta verso Internet?
5. Quali due impostazioni di sicurezza del router dovresti controllare per prime?

Quando hai risposto, mandami le tue risposte e ti dirò cosa rivedere, prima di passare al capitolo 9.

# Capitolo 9: Strumenti di diagnosi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai usare i principali strumenti di diagnosi di rete da Windows: `ping`, `tracert`, `netstat` e `pathping`. Imparerai anche a catturare e leggere il traffico con Wireshark, e a seguire un metodo ordinato per capire dove si trova un problema.

## 9.1 Il metodo prima degli strumenti

Quando una connessione non funziona, la tentazione è riavviare tutto. A volte funziona, ma non impari nulla e il problema può tornare. Un metodo ordinato è più efficace: si procede dal dispositivo più vicino a quello più lontano, un passo alla volta, come si fa con un percorso in un labirinto.

Il metodo è questo:

1. **Il tuo computer funziona?** Controlla che abbia un indirizzo IP valido.
2. **Il router risponde?** Verifica la connessione con il gateway.
3. **Internet risponde?** Verifica la connessione verso un indirizzo esterno.
4. **Il nome funziona?** Verifica la risoluzione DNS.
5. **Il servizio risponde?** Verifica la porta del servizio specifico.

Ogni strumento copre uno di questi passi.

## 9.2 Ping: esiste e risponde?

Il comando `ping` invia messaggi ICMP a un indirizzo e misura il tempo di risposta. Serve a capire se un dispositivo è raggiungibile e quanto è veloce il collegamento.

```
ping 192.168.1.1
ping 8.8.8.8
ping www.google.com
```

Il primo test verifica il router, il secondo la connessione verso Internet con un indirizzo IP, il terzo anche il DNS. Se i primi due funzionano e il terzo no, il problema è probabilmente nella risoluzione dei nomi.

Un'attenzione importante: alcuni server bloccano il ping, quindi un mancato risultato non sempre significa un guasto.

## 9.3 Tracert: qual è il percorso?

Il comando `tracert` mostra i router attraversati per raggiungere una destinazione, con il tempo di risposta di ciascuno.

```
tracert 8.8.8.8
```

Se le prime righe rispondono bene e a un certo punto compaiono asterischi `* * *`, il problema può essere in quel tratto di rete o in un router che non risponde alle richieste. Non sempre è un errore reale.

## 9.4 Pathping: il percorso con statistiche

Il comando `pathping` combina `tracert` e `ping`. Impiega più tempo, ma mostra statistiche di perdita di pacchetti su ogni tappa.

```
pathping 8.8.8.8
```

È utile per capire se un problema è intermittente, cioè se alcuni pacchetti si perdono in modo casuale. Il comando richiede qualche minuto, quindi è meglio usarlo quando il problema si ripresenta.

## 9.5 Netstat: cosa succede sul tuo computer

Nel capitolo 6 abbiamo già usato `netstat -an` per vedere le connessioni attive. Con l'opzione `-b` (da eseguire come amministratore) puoi scoprire quale programma ha aperto ciascuna connessione.

```
netstat -b
```

Serve a rispondere a domande come: "Quale applicazione sta usando la rete in questo momento?". Se noti connessioni che non riconosci, non chiudere nulla a caso: cerca prima il nome del programma online.

## 9.6 Wireshark: il traffico in dettaglio

Wireshark è un programma gratuito che cattura i pacchetti che passano dalla tua scheda di rete e li mostra uno per uno, con il contenuto dei vari livelli che abbiamo studiato. Puoi scaricarlo dal sito ufficiale wireshark.org.

Quando lo apri, scegli l'interfaccia di rete attiva, cioè quella con traffico, e premi il pulsante di avvio della cattura. Poi visita un sito e ferma la cattura.

Per filtrare i pacchetti puoi usare la barra in alto, per esempio:

- `dns`: mostra solo le richieste DNS del capitolo 5;
- `tcp`: mostra solo il traffico TCP del capitolo 6;
- `ip.addr == 8.8.8.8`: mostra solo il traffico verso quell'indirizzo.

Non cercare di capire ogni riga all'inizio. L'obiettivo è riconoscere la struttura: richiesta DNS, poi handshake TCP, poi scambio dei dati.

## 9.7 Esercizio pratico

Esegui in sequenza questi comandi nel Prompt dei comandi e annota i risultati:

```
ping 192.168.1.1
ping 8.8.8.8
ping www.google.com
tracert 8.8.8.8
```

Poi confronta i tempi di risposta tra il router e il server esterno. Di solito il router risponde in pochi millisecondi, mentre il server di Google richiede di più, perché il pacchetto attraversa più reti.

Infine, avvia Wireshark, cattura per trenta secondi mentre navighi su un sito, e applica il filtro `dns`. Cerca la richiesta per il nome del sito e la relativa risposta con l'indirizzo IP.

## Verifica del capitolo

1. Quali sono i cinque passi del metodo di diagnosi, nell'ordine?
2. Cosa indica un ping riuscito verso `8.8.8.8` ma non verso `www.google.com`?
3. Perché a volte `tracert` mostra asterischi senza che ci sia un guasto reale?
4. Qual è la differenza principale tra `tracert` e `pathping`?
5. Quale filtro di Wireshark useresti per vedere solo le richieste DNS?

Quando hai risposto, mandami le tue risposte e ti dirò cosa rivedere, prima di passare al capitolo 10.

# Capitolo 10: Reti e sicurezza di base

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è un firewall, come il NAT contribuisce alla protezione, quali sono le minacce più comuni nelle reti domestiche, e quali misure di base puoi applicare subito. Questo capitolo chiude il Libro 1 e fa da ponte verso il Libro 2, dedicato a Linux.

## 10.1 Perché la sicurezza di rete

Abbiamo visto come i dati viaggiano, come si trovano gli indirizzi e come i dispositivi si collegano. Ma ogni dispositivo connesso è anche un possibile bersaglio. Una rete domestica può essere attaccata per rubare dati, per usare la connessione di altri, o per trasformare un computer in parte di una rete di dispositivi compromessi.

La sicurezza di rete non è un prodotto da installare una volta. È un insieme di scelte e di abitudini che riduce le possibilità di attacco.

## 10.2 Il firewall

Un **firewall** è un sistema che decide quali dati possono entrare o uscire, in base a regole. Può essere un dispositivo dedicato, una funzione del router o un programma installato sul computer.

Windows include il **Firewall di Windows Defender**, che blocca le connessioni in entrata non richieste e controlla i programmi che possono accedere alla rete. Il router di casa spesso ha un firewall integrato, che filtra il traffico verso la rete locale.

Un'analogia: il firewall è il buttafuori di un locale. Controlla chi entra e chi esce, e lascia passare solo chi ha il diritto di farlo.

Puoi verificarne lo stato da Windows cercando "Firewall di Windows Defender" nel menu Start. Dovrebbe risultare attivo per i profili di rete.

## 10.3 Il NAT come protezione parziale

Nel capitolo 8 abbiamo visto che il NAT permette a molti dispositivi di condividere un indirizzo pubblico. Ha anche un effetto difensivo: dall'esterno non puoi raggiungere direttamente un computer di casa, perché non ha un indirizzo pubblico. Le richieste non partite dall'interno vengono di solito scartate.

Attenzione però: il NAT non è un firewall. Non controlla i contenuti e non blocca i programmi malevoli che sono già dentro la rete, per esempio quando un utente apre un allegato infetto. Va considerato come una barriera di base, non come una protezione completa.

## 10.4 Le minacce più comuni

Nelle reti domestiche incontri spesso questi problemi:

- **Password deboli o predefinite**, sul router, sulle telecamere o sui dispositivi smart. È la falla più sfruttata.
- **Software non aggiornato**, con vulnerabilità note già corrette dai produttori.
- **Wi-Fi non protetto o con cifratura obsoleta**, che permette a estranei di collegarsi.
- **Phishing**, cioè messaggi che imitano banche, corrieri o servizi per rubare credenziali.
- **Malware**, cioè programmi dannosi che si installano tramite allegati, siti falsi o download.

Nota che la maggior parte di questi problemi non richiede competenze tecniche per essere evitata. Richiede attenzione e abitudini costanti.

## 10.5 Misure di base da applicare subito

Ti propongo sei misure pratiche:

1. **Cambia la password del router** e usa una password lunga e unica.
2. **Verifica la cifratura WPA2 o WPA3** nella configurazione del Wi-Fi.
3. **Aggiorna il firmware del router** e i sistemi operativi di tutti i dispositivi.
4. **Attiva il firewall di Windows** e controlla che sia attivo su tutti i profili.
5. **Usa l'autenticazione a due fattori** sulle email e sui servizi importanti.
6. **Fai backup regolari** dei dati più importanti, preferibilmente su un supporto separato dal computer.

Non serve applicarle tutte in un giorno. Scegline due e completale questa settimana.

## 10.6 Esercizio pratico

Esegui questi controlli sul tuo computer:

1. Apri **Windows Sicurezza** dal menu Start e verifica che la protezione da virus e minacce sia attiva.
2. Cerca **Firewall di Windows Defender** e controlla che lo stato sia "attivo" per i profili di rete.
3. Nel Prompt dei comandi, digita:

```
netsh advfirewall show allprofiles state
```

Il comando mostra lo stato del firewall per ciascun profilo, cioè Dominio, Privato e Pubblico. Annota quali profili risultano attivi.

4. Accedi alla pagina di configurazione del router, all'indirizzo del gateway che hai annotato nel capitolo 8, e verifica il tipo di cifratura Wi-Fi che stai usando. Non modificare nulla se non sei sicuro.

## Verifica del capitolo

1. Cos'è un firewall, e quale funzione svolge?
2. Perché il NAT non va considerato una protezione completa?
3. Quali sono due delle minacce più comuni nelle reti domestiche?
4. Perché la password predefinita del router è un rischio?
5. Quale comando permette di verificare lo stato del firewall di Windows per tutti i profili?

## Conclusione del Libro 1

Con questo capitolo hai completato le basi di reti: indirizzi, livelli, Ethernet e Wi-Fi, DNS, trasporto, porte, router, strumenti di diagnosi e sicurezza di base. Non è ancora la preparazione di un esperto, ma è il terreno su cui costruire il Libro 2, dedicato a Linux.

Mandami le tue risposte alla verifica, e ti dirò cosa rivedere. Quando sei pronto, possiamo cominciare il Libro 2 partendo dal primo capitolo.

