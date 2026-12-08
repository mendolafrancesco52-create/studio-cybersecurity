# Quiz (scelta multipla), flashcard e aiuti "Se ti blocchi" per il Libro 1.
# Quiz: (domanda, [opzioni], indice_giusta, spiegazione)

EXTRA = {
1: {
 "stuck": [
  "Non trovi il Prompt dei comandi? Premi il tasto Windows, scrivi cmd e premi Invio.",
  "ping risponde \"Richiesta scaduta\"? Controlla di essere connesso al Wi-Fi e riprova tra un minuto.",
  "Vedi più sezioni in ipconfig? Guarda quella che ha un Indirizzo IPv4 compilato (di solito Wi-Fi)."],
 "quiz": [
  ("Cos'è una rete?", ["Un insieme di dispositivi collegati che possono scambiarsi dati", "Un programma per navigare su Internet", "Il cavo che esce dal router", "Un sito web"], 0, "Se due dispositivi sono in rete, possono inviarsi dati: è il requisito fondamentale."),
  ("Cosa significa LAN?", ["Rete locale, come quella di casa o dell'ufficio", "Rete mondiale", "Linea telefonica", "Un tipo di cavo"], 0, "LAN = Local Area Network: collega i dispositivi di un ambiente limitato."),
  ("Perché Internet è \"una rete di reti\"?", ["Perché collega migliaia di reti diverse tra loro", "Perché è gestita da una sola azienda", "Perché funziona solo via cavo", "Perché ogni casa ha due reti"], 0, "Reti di casa, aziende, università e operatori sono collegate tra loro."),
  ("A cosa serve l'indirizzo IP?", ["A sapere dove recapitare i dati, come l'indirizzo su una busta", "A cifrare i dati", "A dare un nome al Wi-Fi", "A misurare la velocità"], 0, "Senza indirizzo il dato non sa dove andare."),
  ("Quale dispositivo collega la rete di casa al resto del mondo?", ["Il router", "La stampante", "La TV", "Il mouse"], 0, "Tutti i dispositivi di casa passano dal router per uscire verso Internet."),
 ],
 "cards": [
  ("Rete", "Insieme di dispositivi collegati che possono scambiarsi dati."),
  ("LAN", "Local Area Network: la rete locale di casa o dell'ufficio."),
  ("Internet", "Una rete di reti: migliaia di reti collegate tra loro."),
  ("Indirizzo IP", "Il numero che identifica un dispositivo in rete, come l'indirizzo su una busta."),
  ("Comando per vedere il tuo IP su Windows", "ipconfig"),
 ]},
2: {
 "stuck": [
  "ipconfig /all mostra troppe righe? Scorri fino alla sezione della connessione attiva (Wi-Fi o Ethernet).",
  "Non vedi il Gateway predefinito? Probabilmente stai guardando una scheda non collegata: cambia sezione.",
  "L'IP pubblico diverso da quello locale è normale: è proprio il punto dell'esercizio."],
 "quiz": [
  ("Com'è fatto un indirizzo IPv4?", ["Quattro numeri da 0 a 255 separati da punti", "Otto gruppi di lettere", "Sei coppie di caratteri", "Un nome come google.com"], 0, "Esempio: 192.168.1.10. Ogni numero è un byte (8 bit)."),
  ("Perché esiste IPv6?", ["Perché gli indirizzi IPv4 si stanno esaurendo", "Perché IPv4 è troppo veloce", "Per sostituire il Wi-Fi", "Per i siti italiani"], 0, "Gli IPv4 sono circa 4 miliardi, troppo pochi per tutti i dispositivi."),
  ("Quale di questi è un indirizzo privato?", ["192.168.1.10", "8.8.8.8", "93.184.216.34", "142.250.180.4"], 0, "192.168.x.x, 10.x.x.x e 172.16-31.x.x sono privati."),
  ("Nella configurazione di rete, quale valore è l'indirizzo del router?", ["Gateway predefinito", "Subnet mask", "Server DNS", "Indirizzo fisico"], 0, "Il gateway è il \"cancello\" da cui escono i dati verso Internet."),
  ("Perché il tuo IP locale è diverso da quello che vedi sui siti \"qual è il mio IP\"?", ["Il router usa un IP pubblico per tutta la casa (NAT)", "Il sito sbaglia", "Il computer ha due schede di rete", "Perché usi IPv6"], 0, "Il computer ha un IP privato; verso Internet il router si presenta con l'IP pubblico."),
 ],
 "cards": [
  ("IPv4", "Quattro numeri da 0 a 255 separati da punti, es. 192.168.1.10."),
  ("IPv6", "Indirizzo lungo, otto gruppi esadecimali separati da due punti. Nato perché gli IPv4 finiscono."),
  ("Indirizzi privati", "192.168.x.x, 10.x.x.x, 172.16.x.x – 172.31.x.x. Valgono solo dentro la rete locale."),
  ("Gateway predefinito", "L'indirizzo del router: il cancello verso Internet."),
  ("Subnet mask", "Indica quale parte dell'indirizzo è la rete e quale il dispositivo, es. 255.255.255.0."),
  ("Comando per tutti i dettagli di rete", "ipconfig /all"),
 ]},
3: {
 "stuck": [
  "tracert impiega tempo? È normale: aspetta fino a 30 righe, poi finisce da solo.",
  "Vedi righe con * * *? Alcuni router non rispondono: non è per forza un guasto.",
  "La prima riga è quasi sempre il tuo router (es. 192.168.1.1)."],
 "quiz": [
  ("Perché la rete è divisa in livelli?", ["Ogni livello si occupa di un compito preciso, così è più semplice", "Per renderla più lenta", "Perché ogni livello è un cavo diverso", "Per motivi legali"], 0, "Come in una spedizione: chi scrive la lettera non guida il camion."),
  ("Quanti livelli hanno OSI e TCP/IP?", ["OSI 7, TCP/IP 4", "OSI 4, TCP/IP 7", "Entrambi 7", "Entrambi 5"], 0, "OSI è il modello teorico a 7 livelli; TCP/IP quello reale a 4."),
  ("In quale livello OSI lavora l'indirizzo IP?", ["Livello 3, Rete", "Livello 1, Fisico", "Livello 4, Trasporto", "Livello 7, Applicazione"], 0, "Il livello di rete sceglie il percorso: lì lavorano IP e router."),
  ("TCP e UDP stanno nel livello...", ["Trasporto", "Fisico", "Presentazione", "Collegamento dati"], 0, "Il trasporto garantisce la consegna (TCP) o punta alla velocità (UDP)."),
  ("Nell'analogia del pacco, cos'è l'incapsulamento?", ["Ogni livello aggiunge le sue etichette al pacco", "Il pacco viene aperto", "Il camion cambia strada", "Il pacco viene cifrato"], 0, "All'arrivo ogni livello legge e toglie la sua etichetta: decapsulamento."),
 ],
 "cards": [
  ("I 7 livelli OSI (dal 7 all'1)", "Applicazione, Presentazione, Sessione, Trasporto, Rete, Collegamento dati, Fisico. Trucco: All People Seem To Need Data Processing."),
  ("I 4 livelli TCP/IP", "Accesso alla rete, Internet, Trasporto, Applicazione."),
  ("Livello di rete (3)", "Sceglie il percorso. Qui lavorano IP e router."),
  ("Livello di collegamento dati (2)", "Collega dispositivi vicini. Qui ci sono MAC e switch."),
  ("Incapsulamento", "Ogni livello aggiunge informazioni (etichette) al dato prima di spedirlo."),
 ]},
4: {
 "stuck": [
  "netsh wlan show interfaces dà errore? Sei collegato via cavo: salta quel passo, va bene così.",
  "In ipconfig /all l'indirizzo MAC si chiama \"Indirizzo fisico\".",
  "arp -a mostra pochi dispositivi? Vede solo quelli contattati di recente: è normale."],
 "quiz": [
  ("Differenza principale tra Ethernet e Wi-Fi?", ["Il mezzo: cavo contro onde radio", "Ethernet funziona solo in ufficio", "Il Wi-Fi non usa indirizzi IP", "Nessuna differenza"], 0, "Lo scopo è lo stesso, cambia solo come viaggia il segnale."),
  ("Chi assegna l'indirizzo MAC?", ["Il produttore della scheda di rete", "Il router", "L'operatore", "Windows"], 0, "È un identificativo fisico della scheda di rete."),
  ("MAC e IP: quale frase è giusta?", ["Il MAC serve nella rete locale, l'IP indica la destinazione finale", "Sono la stessa cosa", "Il MAC cambia ogni giorno", "L'IP è scritto nella scheda"], 0, "MAC = livello 2 (collegamento), IP = livello 3 (rete)."),
  ("Cosa fa lo switch?", ["Invia ogni messaggio solo alla porta giusta guardando il MAC", "Collega la casa a Internet", "Traduce i nomi in IP", "Cifra il Wi-Fi"], 0, "Così la rete è più efficiente e più sicura."),
  ("Quale banda Wi-Fi attraversa meglio i muri?", ["2,4 GHz", "5 GHz", "6 GHz", "Sono tutte uguali"], 0, "2,4 GHz copre di più ma è più lenta e affollata."),
 ],
 "cards": [
  ("Indirizzo MAC", "Identificativo fisico della scheda di rete, es. A4-5E-60-C3-1B-7F. Lo assegna il produttore."),
  ("Switch", "Collega i dispositivi della rete locale e manda ogni messaggio solo alla porta giusta."),
  ("2,4 GHz vs 5 GHz", "2,4: più portata, più lenta. 5: più veloce, meno portata."),
  ("RJ45", "Il connettore dei cavi Ethernet."),
  ("arp -a", "Mostra la tabella che collega indirizzi IP e indirizzi MAC."),
 ]},
5: {
 "stuck": [
  "nslookup dice \"Risposta da un server non autorevole\"? È normale: significa che la risposta arriva da una cache.",
  "ipconfig /displaydns è lunghissimo? Premi Ctrl+F nella finestra, oppure usa: ipconfig /displaydns | findstr wikipedia",
  "Vedi più indirizzi IP per lo stesso sito? Normale: i siti grandi hanno molti server."],
 "quiz": [
  ("Perché serve il DNS?", ["Traduce i nomi dei siti in indirizzi IP", "Rende Internet più veloce", "Blocca i virus", "Assegna gli IP ai dispositivi di casa"], 0, "Le reti capiscono solo gli IP, noi ricordiamo i nomi."),
  ("Nell'analogia della rubrica, il server DNS è...", ["La rubrica che ti dà il numero", "La persona che chiami", "Il telefono", "La bolletta"], 0, "Cerchi un nome e ricevi il numero (l'IP)."),
  ("In www.example.com, qual è il dominio di primo livello?", [".com", "www", "example", "example.com"], 0, "Il nome si legge da destra: .com è il TLD."),
  ("Cosa succede se la risposta è già in cache?", ["Il computer la usa subito senza rifare tutto il percorso", "Il sito non si apre", "Chiede ai server root", "Cancella la cache"], 0, "Per questo la risoluzione spesso richiede pochi millisecondi."),
  ("Quale record associa un nome a un IPv4?", ["A", "AAAA", "MX", "CNAME"], 0, "AAAA è per IPv6, MX per la posta, CNAME per gli alias."),
 ],
 "cards": [
  ("DNS", "Domain Name System: la rubrica di Internet, traduce nomi in IP."),
  ("TLD", "Dominio di primo livello: .com, .it, .org…"),
  ("Record A / AAAA", "A: nome → IPv4. AAAA: nome → IPv6."),
  ("Record MX e CNAME", "MX: server di posta. CNAME: alias verso un altro nome."),
  ("Comando per interrogare il DNS", "nslookup www.wikipedia.org"),
  ("Ordine della risoluzione", "Cache locale → server DNS → root → TLD → server autoritativo."),
 ]},
6: {
 "stuck": [
  "netstat -an produce una lista lunghissima? Usa netstat -an | more e premi spazio per scorrere.",
  "Non trovi ESTABLISHED? Apri un sito nel browser e rilancia subito il comando.",
  "Le righe UDP non hanno stato: è normale, UDP non crea connessioni."],
 "quiz": [
  ("Cosa fa il livello di trasporto?", ["Consegna i dati all'applicazione giusta sul computer", "Sceglie il percorso tra le città", "Trasforma i dati in segnali", "Mostra i siti"], 0, "L'IP porta il pacco al palazzo, il trasporto all'appartamento giusto."),
  ("Il three-way handshake serve a...", ["Stabilire una connessione TCP prima di inviare dati", "Cifrare i dati", "Trovare l'IP di un sito", "Velocizzare UDP"], 0, "Richiesta, conferma, conferma: poi si parla."),
  ("Perché il web usa TCP?", ["Perché ogni dato deve arrivare completo e in ordine", "Perché è più veloce di UDP", "Perché UDP non esiste su Windows", "Perché non serve connessione"], 0, "Una pagina con pezzi mancanti non funzionerebbe."),
  ("Quando conviene UDP?", ["Videochiamate e giochi online, dove conta la velocità", "Scaricare un file importante", "Inviare un'email", "Accedere con SSH"], 0, "Meglio perdere un frammento che aspettare la ritrasmissione."),
  ("In netstat, ESTABLISHED significa...", ["Connessione attiva", "Porta in attesa", "Connessione chiusa", "Errore"], 0, "LISTENING invece indica una porta in attesa di richieste."),
 ],
 "cards": [
  ("TCP", "Affidabile, con connessione, ordinato. Come una raccomandata con ricevuta."),
  ("UDP", "Veloce, senza connessione, senza garanzie. Come un volantino lanciato."),
  ("Three-way handshake", "Richiesta, conferma, conferma: apre una connessione TCP."),
  ("ESTABLISHED / LISTENING", "Connessione attiva / porta in attesa di richieste."),
  ("Esempi di UDP", "Streaming, videochiamate, giochi online, richieste DNS."),
 ]},
7: {
 "stuck": [
  "\"Accesso negato\"? Il Prompt va aperto come amministratore: clic destro → Esegui come amministratore.",
  "Test-NetConnection non è riconosciuto? Lo stai scrivendo nel Prompt dei comandi: aprilo in PowerShell.",
  "In tasklist | findstr <PID> togli le parentesi < >: scrivi solo il numero."],
 "quiz": [
  ("Perché servono le porte oltre all'IP?", ["Per sapere a quale applicazione consegnare il dato", "Per rendere l'IP più corto", "Per collegare i cavi", "Per il Wi-Fi"], 0, "L'IP è il palazzo, la porta è l'appartamento."),
  ("Quale intervallo sono le porte well-known?", ["0-1023", "1024-49151", "49152-65535", "0-65535"], 0, "Riservate ai servizi più comuni."),
  ("Porta standard di HTTPS?", ["443", "80", "22", "53"], 0, "80 è HTTP non cifrato, 22 SSH, 53 DNS."),
  ("Quando una porta aperta diventa un rischio?", ["Quando un servizio inutile è esposto a Internet o non aggiornato", "Sempre, appena è aperta", "Mai", "Solo di notte"], 0, "Regola: tieni aperte solo le porte che servono e aggiorna i programmi."),
  ("Dove si esegue Test-NetConnection?", ["In PowerShell", "Nel Prompt dei comandi", "Nel browser", "Nel router"], 0, "È un comando di PowerShell."),
 ],
 "cards": [
  ("Porta", "Numero da 0 a 65535 che indica l'applicazione di destinazione."),
  ("22 / 53 / 80 / 443", "SSH / DNS / HTTP / HTTPS."),
  ("3389", "RDP, desktop remoto di Windows. Pericoloso se esposto su Internet."),
  ("Porte dinamiche", "49152-65535: usate dal tuo computer come porta sorgente temporanea."),
  ("Trovare le porte in ascolto", "netstat -ano | findstr LISTENING"),
 ]},
8: {
 "stuck": [
  "La pagina del router non si apre? Prova l'altro indirizzo comune: 192.168.0.1, oppure usa quello del tuo Gateway.",
  "Non conosci la password del router? Spesso è sull'etichetta sotto il dispositivo. Non cambiare nulla per ora.",
  "route print è lungo: cerca la sezione \"Route attive\" e la riga 0.0.0.0."],
 "quiz": [
  ("Differenza tra switch e router?", ["Lo switch collega dispositivi nella stessa rete, il router collega reti diverse", "Sono la stessa cosa", "Il router usa solo il MAC", "Lo switch collega a Internet"], 0, "Switch = corridoio del condominio, router = portone verso la strada."),
  ("Cos'è il gateway?", ["Un ruolo: il punto di uscita verso un'altra rete (a casa, l'IP del router)", "Un tipo di cavo", "Un sito web", "Un antivirus"], 0, "Non è un apparecchio, è il punto da cui si esce."),
  ("Cosa c'è dentro il \"modem\" dell'operatore?", ["Modem, router, switch e access point Wi-Fi", "Solo un modem", "Un computer e una stampante", "Solo un access point"], 0, "Sono quattro funzioni in una scatola."),
  ("Cosa fa il NAT?", ["Sostituisce l'IP privato con quello pubblico e ricorda a chi rispondere", "Cifra il Wi-Fi", "Traduce i nomi in IP", "Blocca tutti i virus"], 0, "Come un centralinista che smista le chiamate agli interni."),
  ("Quale cifratura Wi-Fi evitare?", ["WEP", "WPA2", "WPA3", "Nessuna"], 0, "WEP è obsoleto e insicuro: usa WPA2 o WPA3."),
 ],
 "cards": [
  ("Router", "Collega reti diverse e sceglie la strada in base all'IP."),
  ("Gateway", "Il punto di uscita verso un'altra rete. A casa: l'IP del router."),
  ("NAT", "Fa condividere un IP pubblico a tutti i dispositivi di casa."),
  ("Impostazioni del router da controllare", "Password admin, password e cifratura Wi-Fi (WPA2/WPA3), firmware, accesso remoto."),
  ("Rotta predefinita", "In route print: destinazione 0.0.0.0, maschera 0.0.0.0."),
 ]},
9: {
 "stuck": [
  "Wireshark non vede traffico? Scegli l'interfaccia con la linea che si muove (di solito Wi-Fi).",
  "Durante l'installazione di Wireshark accetta anche Npcap: serve per catturare.",
  "pathping impiega minuti? È normale, lascialo finire."],
 "quiz": [
  ("Primo passo del metodo di diagnosi?", ["Controllare che il tuo computer abbia un IP valido", "Riavviare il router", "Controllare il DNS", "Chiamare l'operatore"], 0, "Si va dal più vicino al più lontano: computer, router, Internet, nome, servizio."),
  ("ping 8.8.8.8 funziona, ping www.google.com no. Dov'è il problema?", ["Nella risoluzione dei nomi (DNS)", "Nel cavo", "Nel router", "Nel sito di Google"], 0, "L'IP raggiunge Internet, quindi manca la traduzione del nome."),
  ("Perché tracert può mostrare * * * senza guasti?", ["Alcuni router non rispondono a quelle richieste", "Il computer è spento", "Il DNS non funziona", "Wireshark è aperto"], 0, "Non sempre è un errore reale."),
  ("Differenza tra tracert e pathping?", ["pathping aggiunge statistiche di perdita su ogni tappa", "tracert è più lento", "pathping mostra solo il DNS", "Nessuna"], 0, "Utile per problemi intermittenti."),
  ("Filtro Wireshark per vedere solo il DNS?", ["dns", "tcp", "ip.addr == 8.8.8.8", "http"], 0, "Scrivilo nella barra in alto e premi Invio."),
 ],
 "cards": [
  ("Metodo di diagnosi (5 passi)", "1 computer ha IP? 2 router risponde? 3 Internet risponde? 4 il nome (DNS) funziona? 5 il servizio risponde?"),
  ("ping", "Verifica se un indirizzo risponde e quanto è veloce (ICMP)."),
  ("tracert", "Mostra i router attraversati fino alla destinazione."),
  ("pathping", "tracert + ping: statistiche di perdita per ogni tappa."),
  ("Wireshark", "Cattura i pacchetti. Filtri utili: dns, tcp, ip.addr == …"),
 ]},
10: {
 "stuck": [
  "netsh advfirewall dà errore? Controlla di averlo scritto tutto attaccato: allprofiles.",
  "Un profilo del firewall risulta OFF? Annotalo e attivalo da Windows Sicurezza → Firewall e protezione rete.",
  "Non sei sicuro di un'impostazione del router? Non toccarla: osservare basta."],
 "quiz": [
  ("Cos'è un firewall?", ["Un sistema che decide, con regole, quali dati entrano o escono", "Un antivirus", "Un tipo di router", "Una password"], 0, "Il buttafuori del locale."),
  ("Perché il NAT non è una protezione completa?", ["Non controlla i contenuti né blocca malware già dentro la rete", "Perché è lento", "Perché funziona solo su IPv6", "Perché è un virus"], 0, "È una barriera di base, non un firewall."),
  ("Qual è la falla più sfruttata nelle reti di casa?", ["Password deboli o predefinite", "Cavi troppo lunghi", "Troppi dispositivi", "Wi-Fi a 5 GHz"], 0, "Spesso la password è stampata sull'etichetta: chiunque la può trovare."),
  ("Quale comando mostra lo stato del firewall per tutti i profili?", ["netsh advfirewall show allprofiles state", "ipconfig /all", "netstat -an", "arp -a"], 0, "Mostra i profili Dominio, Privato e Pubblico."),
  ("Una misura di base da applicare subito?", ["Autenticazione a due fattori sulle email", "Disattivare il firewall", "Usare WEP", "Lasciare la password del router predefinita"], 0, "Altre: cambiare password router, WPA2/3, aggiornamenti, backup."),
 ],
 "cards": [
  ("Firewall", "Sistema che filtra il traffico in entrata e uscita in base a regole."),
  ("NAT e sicurezza", "Nasconde i dispositivi di casa, ma non è un firewall."),
  ("Minacce comuni", "Password deboli, software non aggiornato, Wi-Fi debole, phishing, malware."),
  ("6 misure di base", "Password router, WPA2/3, aggiornamenti, firewall attivo, 2FA, backup."),
  ("Phishing", "Messaggi che imitano banche o servizi per rubare credenziali."),
 ]},
}
