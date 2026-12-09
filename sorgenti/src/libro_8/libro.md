# Capitolo 1: Che cos'è il malware

## Obiettivo del capitolo

Alla fine di questo capitolo saprai definire il malware, riconoscerne le famiglie principali e spiegare a cosa serve analizzarlo dal punto di vista di chi difende.

## 1.1 Una definizione

**Malware** (*malicious software*) è qualsiasi programma creato per svolgere azioni dannose o non volute dall'utente: rubare dati, ottenere accessi, bloccare sistemi, usare risorse altrui. Non è una categoria tecnica unica, ma uno scopo.

## 1.2 Le famiglie principali

- **Virus e worm**: si diffondono, i primi attaccandosi ad altri file, i secondi autonomamente in rete.
- **Trojan**: sembrano programmi utili ma fanno altro (dal mito del cavallo di Troia).
- **Ransomware**: rende inaccessibili i dati e chiede un riscatto.
- **Spyware e infostealer**: raccolgono informazioni (password, cookie, documenti).
- **Backdoor e RAT** (*Remote Access Trojan*): lasciano all'avversario un accesso a distanza.
- **Botnet**: reti di computer infetti controllati da lontano.
- **Cryptominer**: usano la potenza del tuo computer per generare criptovalute.
- **Loader e dropper**: scaricano o installano altri programmi dannosi.
- **Rootkit**: nascondono la presenza dell'avversario.
- **Adware** e **PUP**: programmi indesiderati, spesso invasivi.

Molti attacchi reali combinano più componenti.

## 1.3 Come arriva

I percorsi più comuni (Libri 3 e 7): allegati e link di phishing, siti compromessi, software scaricato da fonti non ufficiali, supporti rimovibili, vulnerabilità non corrette, accessi con credenziali rubate, dipendenze compromesse (Libro 5).

## 1.4 Perché si analizza

Chi difende analizza il malware per:

- capire **cosa fa** un campione trovato su un sistema;
- ricavare **indicatori di compromissione** (IoC): indirizzi, domini, nomi di file, hash;
- scrivere **regole di rilevamento** (Libro 7);

- capire **l'impatto** di un incidente e cosa è stato toccato;
- decidere come **eliminarlo** e come impedire che torni.

## 1.5 Il confine etico e legale

Questo libro insegna ad **analizzare** il malware in modo sicuro, non a **crearlo**. Creare, diffondere o usare malware contro sistemi altrui è illegale e danneggia persone reali. Le competenze difensive si basano su campioni **ottenuti da fonti legittime** (archivi per ricercatori, piattaforme didattiche, incidenti nella propria organizzazione) e su un **laboratorio isolato**. In questo libro, gli esercizi usano file **innocui** creati da te.

## 1.6 Esercizio pratico

Esercizio di ricerca e scrittura.

1. Cerca la descrizione pubblica di un ransomware famoso a tua scelta (nelle schede dei CERT o nei rapporti di aziende di sicurezza). Annota: come si diffondeva, che cosa danneggiava, quali misure di difesa venivano consigliate.
2. Su un foglio, per ciascuna famiglia del paragrafo 1.2 scrivi una frase con parole tue, senza copiare.
3. Rispondi: quale misura difensiva del Libro 7, capitolo 9 avrebbe ridotto più danni nel caso che hai letto?

## Verifica del capitolo

1. Cos'è il malware e perché non è una categoria puramente tecnica?
2. Qual è la differenza tra virus e worm?
3. Cosa fanno un loader e un dropper?
4. A cosa serve analizzare un campione, per chi difende?
5. Perché in questo libro non si crea malware?

# Capitolo 2: Il laboratorio di analisi sicuro

## Obiettivo del capitolo

Alla fine di questo capitolo saprai preparare un laboratorio isolato e conoscerai le regole di sicurezza per maneggiare campioni sospetti.

## 2.1 Il principio

Un campione sospetto va trattato come un **materiale pericoloso**: si maneggia solo in un ambiente **isolato** e **ripristinabile**, in modo che non possa uscire né danneggiare i tuoi dati. Analogia: un biologo non apre un campione in cucina.

## 2.2 Gli elementi del laboratorio

- una **macchina virtuale dedicata** (VirtualBox), non quella dove tieni i tuoi dati;
- **nessuna cartella condivisa** né funzioni di copia e incolla tra host e VM;
- **rete isolata** o disattivata (rete solo-host o scollegata). Se serve un'osservazione di rete, si usa una rete interna controllata, mai la tua rete di casa;
- **snapshot** pulito, a cui tornare dopo ogni analisi;
- **strumenti già installati** prima di isolare la VM;
- un **quaderno** per gli appunti (Libro 6, capitolo 3).

Per l'analisi **statica** (che non esegue il campione) il rischio è molto più basso che per l'analisi dinamica, ma si usano comunque le stesse precauzioni.

## 2.3 Regole di maneggiamento

- **mai eseguire** un campione fuori dal laboratorio, nemmeno "per vedere";
- rinomina i campioni con un'estensione innocua (per esempio `.sample`) e conservali in una cartella apposita, per evitare aperture accidentali;
- conserva i campioni in un archivio **protetto da password**, secondo la convenzione diffusa tra i ricercatori;
- **non inviare** campioni di altri o contenenti dati riservati a servizi pubblici senza permesso;
- se il campione viene da un'organizzazione, segui le sue regole e le norme sui dati;
- dopo l'analisi, **ripristina lo snapshot**.

## 2.4 Dove si ottengono campioni legittimi

Archivi per ricercatori, come **MalwareBazaar** (abuse.ch) e simili, richiedono registrazione e il rispetto delle condizioni d'uso. Le piattaforme didattiche (TryHackMe, CyberDefenders, Blue Team Labs) forniscono casi guidati. Prima di scaricare un campione reale, assicurati di avere esperienza e un laboratorio solido; da principiante, comincia dai casi guidati.

## 2.5 Esercizio pratico

1. In VirtualBox crea una **nuova VM Ubuntu** chiamata `Analisi`, con 2-4 GB di RAM e disco da 20 GB.
2. Installa gli strumenti che userai (con la rete attiva, **prima** dell'isolamento):

```
 sudo apt update
 sudo apt install -y binutils file xxd python3-pip yara
```

1. Disattiva le cartelle condivise e gli appunti condivisi (Impostazioni, Generale, Avanzate; Condivisione cartelle).
2. Cambia la rete della VM in **Rete interna** o **Solo host**.
3. Crea uno snapshot chiamato `pulita`.

Annota nel quaderno ogni impostazione, e rispondi: quale rischio riduce ciascuna?

## Verifica del capitolo

1. Perché si usa una VM dedicata?
2. Perché si disattivano cartelle condivise e appunti?
3. Cosa fa uno snapshot, in questo contesto?
4. Perché si rinominano i campioni con un'estensione innocua?
5. Perché i principianti partono dai casi guidati?

# Capitolo 3: Analisi statica di base

## Obiettivo del capitolo

Alla fine di questo capitolo saprai raccogliere le prime informazioni su un file **senza eseguirlo**: tipo, hash, stringhe e intestazioni.

## 3.1 Che cos'è l'analisi statica

L'**analisi statica** studia un file senza farlo girare. È più sicura dell'analisi dinamica e dà informazioni preziose: tipo di file, dimensione, hash, testi leggibili, struttura interna.

## 3.2 Il tipo di file

L'estensione può mentire: un file chiamato `fattura.pdf` potrebbe essere un eseguibile. Il comando `file` guarda i primi byte del file (la **firma** o *magic number*) e dice cosa è davvero.

## 3.3 L'hash

L'**hash** (Libro 3) è l'impronta digitale del file. Serve a identificarlo in modo univoco, a cercarlo in database di reputazione (per esempio VirusTotal, **cercando solo l'hash**, senza caricare il file) e a scrivere indicatori. Si usano di solito **SHA-256** e **MD5** (quest'ultimo solo come identificativo, non per sicurezza).

## 3.4 Le stringhe

Il comando `strings` estrae le sequenze di caratteri leggibili da un file binario: indirizzi, nomi di funzioni, messaggi, percorsi. Possono rivelare cosa può fare un programma. Ma un autore attento può cifrarle o nasconderle: l'assenza di stringhe non prova nulla.

## 3.5 La struttura dei file eseguibili

- Windows: formato **PE** (*Portable Executable*), con sezioni per codice, dati e risorse, e una tabella delle **funzioni importate** dalle librerie di sistema. Le importazioni indicano le capacità del programma (rete, file, registro, processi).
- Linux: formato **ELF**.

Altri segnali: **entropia** alta in una sezione (suggerisce dati compressi o cifrati, cioè un possibile *packer*), nomi di sezione strani, dimensioni anomale.

## 3.6 Cosa non fa l'analisi statica

Un file può essere **offuscato** o **impacchettato**: il contenuto reale emerge solo quando viene eseguito. Per questo l'analisi statica è il primo passo e si combina con altri (capitolo 4).

## 3.7 Esercizio pratico

Esercitati su **file innocui**: programmi del tuo sistema, che puoi esaminare senza rischi. Nella VM `Analisi` (con snapshot `pulita`):

```
 file /bin/ls
 sha256sum /bin/ls
 md5sum /bin/ls
 ls -l /bin/ls
 strings /bin/ls | head -40
 xxd /bin/ls | head -4
```

Annota: il tipo di file (ELF), la dimensione, gli hash, tre stringhe riconoscibili e i primi byte (nota la firma `7f 45 4c 46`, che nella forma testuale compare come `ELF`).

Poi confronta con un file di testo e un'immagine:

```
 echo "ciao" > prova.txt
 file prova.txt
```

Infine cerca su un sito di reputazione **solo l'hash** di `/bin/ls` (per esempio la ricerca per hash di VirusTotal) e annota cosa dice. Un file di sistema legittimo dovrebbe risultare noto e pulito, anche se l'hash dipende dalla versione.

## Verifica del capitolo

1. Cos'è l'analisi statica e perché è più sicura?
2. Perché non ci si fida dell'estensione di un file?
3. Perché si cerca l'hash e non si carica il file?
4. Cosa può rivelare `strings`, e cosa non prova la sua assenza?
5. Cos'è la tabella delle importazioni di un PE?

# Capitolo 4: Analisi dinamica e sandbox

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è l'analisi dinamica, cosa osserva e come usare le sandbox online in modo responsabile.

## 4.1 Eseguire per osservare

L'**analisi dinamica** esegue il campione in un ambiente controllato e ne osserva il comportamento: quali file crea o modifica, quali processi avvia, quali chiavi di registro tocca, con quali indirizzi cerca di comunicare. Mostra cosa fa **davvero**, anche se il codice era offuscato.

I rischi sono maggiori, quindi richiede un laboratorio solido (capitolo 2) e, per un principiante, **conviene cominciare dai servizi di sandbox**.

## 4.2 Le sandbox

Una **sandbox** è un ambiente isolato che esegue il campione e produce un **rapporto** del comportamento. Servizi gratuiti o con piano gratuito, tra cui **ANY.RUN**, **Hybrid Analysis** e **Joe Sandbox**, hanno regole d'uso e limiti, e **gli invii possono diventare pubblici**: non caricare mai file riservati o appartenenti a un cliente. **Cuckoo/CAPE** sono sandbox open source da installare nel proprio laboratorio, ma richiedono competenze di amministrazione.

## 4.3 Cosa si osserva

- **processi**: quali programmi vengono avviati e da chi;
- **file**: creati, modificati, cancellati; cartelle usate per l'avvio automatico;
- **registro** (Windows): chiavi di persistenza;
- **rete**: domini DNS richiesti, indirizzi contattati, protocolli (Libri 4 e 7);
- **persistenza**: come il programma si assicura di ripartire all'avvio;
- **tentativi di evasione**: controlli per capire se gira in una sandbox.

## 4.4 Gli strumenti dell'osservazione

Per Windows: **Process Monitor** e **Process Explorer** (Sysinternals) per file e processi, **Wireshark** per la rete (Libro 4), **Sysmon** (Libro 7). L'obiettivo è la **cronologia** di ciò che accade.

## 4.5 Le tecniche di evasione

Alcuni campioni cercano di accorgersi che sono osservati: controllano se girano in una VM, ritardano l'azione, richiedono un'interazione. Per questo ogni rapporto di sandbox va letto con spirito critico: **un comportamento assente non dimostra che il campione sia innocuo**.

## 4.6 Esercizio pratico

Senza campioni dannosi.

1. Cerca nei siti pubblici di una sandbox (ANY.RUN, Hybrid Analysis) i **rapporti pubblici di esempio** già pubblicati per malware noti e leggili senza eseguire nulla. Per uno di essi annota: processi avviati, domini contattati, meccanismo di persistenza, gravità assegnata.
2. Confronta ciò che trovi con il paragrafo 4.3: quali categorie compaiono?
3. Scrivi tre righe: cosa avrebbe dovuto fare un SOC (Libro 7) per rilevare questo comportamento?

## Verifica del capitolo

1. Qual è la differenza tra analisi statica e dinamica?
2. Perché un principiante comincia dalle sandbox?
3. Quali precauzioni valgono prima di caricare un file in una sandbox pubblica?
4. Cosa osserva un analista durante l'esecuzione?
5. Perché un comportamento assente non dimostra che un campione sia innocuo?

# Capitolo 5: Indicatori, regole e rilevamento

## Obiettivo del capitolo

Alla fine di questo capitolo saprai estrarre indicatori di compromissione e scrivere una semplice regola YARA per riconoscere un file di **prova** creato da te.

## 5.1 Gli indicatori di compromissione (IoC)

Un **IoC** è una traccia osservabile che indica una possibile compromissione: hash di file, indirizzi IP, domini, URL, nomi di file e percorsi, chiavi di registro, nomi di servizio, utenti creati. Si condividono tra difensori. Hanno un limite: **invecchiano in fretta** (Libro 7) e un avversario può cambiarli facilmente.

## 5.2 Comportamenti e TTP

Più utile e duraturo è descrivere il **comportamento** (le tattiche, tecniche e procedure, TTP) con **MITRE ATT&CK**: per esempio "il programma si avvia all'accensione creando un'attività pianificata". Rilevare comportamenti è più robusto che rilevare un singolo hash.

## 5.3 YARA

**YARA** è uno strumento per scrivere regole che riconoscono file in base a testi, sequenze di byte o condizioni. È molto usato dai ricercatori. Una regola ha tre parti:

- **meta**: descrizione, autore, data;
- **strings**: gli elementi da cercare;
- **condition**: quando la regola scatta.

Una buona regola cerca **combinazioni** di elementi caratteristici, non uno solo, per ridurre i falsi positivi, e viene provata su file legittimi.

## 5.4 Esercizio pratico

Creiamo un file **innocuo** di prova e una regola per riconoscerlo. Nella VM `Analisi`, in una cartella `~/campioni`:

```
 mkdir -p ~/campioni
 cd ~/campioni
 printf "FILE_DI_PROVA_DIDATTICO\nnome=Libro8\nversione=1\n" \
   > prova.sample
```

Questo file è solo testo e non fa nulla. Ora crea `regola_prova.yar`:

```
 rule File_Di_Prova_Didattico
 {
     meta:
         description = "Riconosce il file di prova del Libro 8"
         author = "il tuo nome"
```

```
     strings:
         $a = "FILE_DI_PROVA_DIDATTICO"
         $b = "nome=Libro8"
```

```
     condition:
         all of them
 }
```

Esegui la regola:

```
 yara regola_prova.yar prova.sample
 yara -r regola_prova.yar /bin
```

La prima riga deve segnalare il file di prova, la seconda non deve segnalare nulla tra i programmi di sistema. Poi:

1. cambia la condizione in `any of them` e rifai le due prove: cosa cambia?
2. modifica il testo del file (per esempio sostituendo `Libro8`) e rifai la prova: la regola lo vede ancora? Cosa ne deduci sui limiti delle regole basate su testi fissi?
3. annota nel quaderno la **scheda** della regola: cosa rileva, falsi positivi possibili, cosa fa l'analista quando scatta.

## Verifica del capitolo

1. Cos'è un IoC e perché ha vita breve?
2. Cosa sono i TTP?
3. Quali sono le tre parti di una regola YARA?
4. Perché si cercano combinazioni di elementi?
5. Perché una regola va provata su file legittimi?

# Capitolo 6: Documenti e script sospetti

## Obiettivo del capitolo

Alla fine di questo capitolo saprai riconoscere i segnali di un documento o di uno script sospetto e leggerli in modo **sicuro**, senza eseguirli.

## 6.1 Non solo programmi

Molti attacchi non usano programmi compilati ma **documenti** (Office, PDF) e **script** (PowerShell, JavaScript, Bash, Python), perché sono facili da inviare e si fidano di strumenti già presenti. L'analisi parte sempre senza eseguire nulla.

## 6.2 Segnali nei documenti

- richiesta di **abilitare i contenuti** o le **macro** per vedere il documento;
- presenza di macro o di oggetti incorporati senza un motivo chiaro;
- documento che **scarica** altro o avvia un altro programma;
- immagini sfocate che spingono a cliccare un pulsante;
- mittente, oggetto e tono incoerenti (Libro 3, capitolo sul phishing).

Chi analizza usa strumenti che **elencano** il contenuto del documento (macro, collegamenti, oggetti) senza aprirlo come farebbe l'applicazione, per esempio gli strumenti Python **oletools** per i file Office e quelli per i PDF.

## 6.3 Segnali negli script

Gli script sono testo: si possono **leggere**. Ciò che deve insospettire:

- testo **illeggibile o codificato** (lunghe sequenze senza senso, codifica Base64) che viene decodificato e poi eseguito;
- download di contenuti da indirizzi e successiva esecuzione;
- comandi che disattivano protezioni o registri;
- tentativi di creare persistenza (attività pianificate, servizi).

La **codifica** non è cifratura: Base64 si decodifica da sé, e farlo **come testo, senza eseguire**, è un modo sicuro di capire cosa farebbe.

## 6.4 Regola d'oro

**Leggere non è eseguire.** Mai copiare in una console un comando di un campione per "vedere cosa succede". Si decodifica, si legge, si annota, e se serve osservare il comportamento si usa una sandbox.

## 6.5 Esercizio pratico

Esercizio con un testo **innocuo** creato da te.

```
 echo "questo testo e' solo una prova didattica" | base64
 echo "cXVlc3RvIHRlc3RvIGUnIHNvbG8gdW5hIHByb3ZhIGRpZGF0dGljYQo=" \
   | base64 -d
```

Annota cosa fanno i due comandi. Poi codifica una frase tua e decodificala. Rispondi: perché Base64 non è una protezione? In quale modo può confondere un lettore frettoloso?

Quindi esamina un **esempio di annuncio di phishing** (un testo inventato): scrivi una tabella con cinque segnali di sospetto (mittente, tono di urgenza, collegamento, allegato, richiesta di abilitare contenuti) e come verificheresti ciascuno **senza cliccare**.

## Verifica del capitolo

1. Perché gli attaccanti usano documenti e script?
2. Qual è il segnale tipico di un documento sospetto con macro?
3. Perché Base64 non è cifratura?
4. Cosa significa "leggere non è eseguire"?
5. Come si decodifica un contenuto codificato in modo sicuro?

# Capitolo 7: Ransomware e infostealer dal

**lato della difesa**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare come si presentano e si contrastano due delle famiglie più comuni, quali segnali precoci cercare e come ci si prepara.

## 7.1 Ransomware

Il **ransomware** rende inaccessibili i dati e chiede un riscatto. Gli attacchi moderni spesso sono **in più fasi**: accesso iniziale (phishing, credenziali rubate, vulnerabilità), movimento nella rete, **furto dei dati** (doppia estorsione) e solo alla fine la cifratura. Questo significa che ci sono **molte occasioni per rilevarli prima della cifratura finale**.

Segnali precoci: accessi insoliti, nuovi account amministrativi, uso anomalo di strumenti di amministrazione remota, cancellazione di copie di ripristino, grandi trasferimenti verso l'esterno, disattivazione dei controlli di sicurezza.

Cosa conta di più:

- **backup** separati, protetti e **provati** nel ripristino;
- **MFA** e accessi remoti protetti;
- **aggiornamenti** rapidi dei sistemi esposti;
- **segmentazione** e privilegio minimo;
- **monitoraggio** e **piani di risposta** (Libro 7);
- **esercitazioni**.

Pagare il riscatto non garantisce il recupero dei dati, può finanziare altri attacchi e a volte comporta rischi legali: la decisione spetta alla direzione, con consulenza legale e specialisti, e si pianifica **prima**.

## 7.2 Infostealer

Un **infostealer** raccoglie credenziali, cookie di sessione, dati dei browser e portafogli di criptovalute. Spesso arriva con software scaricato da fonti non ufficiali o con finti installatori. Le informazioni rubate vengono poi usate o vendute.

Difese:

- scaricare programmi solo dai **siti ufficiali**;
- **gestore di password** e **MFA** resistente al phishing (chiavi di sicurezza), che limita il danno di una password rubata;
- non salvare password nel browser su computer condivisi o poco protetti;

- se si sospetta un'infezione: **isolare** il computer, **cambiare** le password da un altro dispositivo pulito, **revocare** le sessioni attive e avvisare chi di dovere.

## 7.3 Cosa insegnano queste famiglie

La maggior parte dei danni deriva da **pratiche di base mancanti**, non da tecniche sofisticate: password riutilizzate, mancanza di MFA, backup assenti, sistemi non aggiornati. L'analisi del malware serve a capire **come** è successo, ma la prevenzione resta nelle basi.

## 7.4 Esercizio pratico

**Parte 1: il tuo piano di backup.** Applica la regola **3-2-1** ai tuoi file importanti: almeno **3 copie**, su **2 supporti** diversi, di cui **1 fuori sede** (o scollegata). Scrivi nel quaderno cosa hai oggi e cosa manca. Poi **prova a ripristinare** un file di prova da una copia.

**Parte 2: la tua igiene delle credenziali.** Verifica sul sito Have I Been Pwned (usando solo il **tuo** indirizzo e-mail) se compare in violazioni note; poi controlla che per i tuoi account importanti: la password sia unica, ci sia l'MFA attiva, esistano codici di recupero salvati in modo sicuro.

**Parte 3: un piano di risposta.** Scrivi un **playbook** di sei passi per "sospetto infostealer su un portatile personale": isolamento, dispositivo pulito, cambio di password, revoca delle sessioni, controllo degli account, verifica e prevenzione.

## Verifica del capitolo

1. Perché un ransomware moderno si può rilevare prima della cifratura?
2. Cos'è la doppia estorsione?
3. Cosa significa la regola di backup 3-2-1?
4. Come limita i danni di un infostealer l'MFA con chiave di sicurezza?
5. Cosa fai se sospetti un'infezione da infostealer?

# Capitolo 8: Il rapporto di analisi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai scrivere un rapporto di analisi di un campione utile per il SOC, per la direzione e per chi deve difendere.

## 8.1 Per chi scrivi

- **chi decide**: vuole sapere gravità, impatto e cosa fare;
- **il SOC e chi risponde**: vuole indicatori, comportamenti e regole;
- **chi gestirà un caso simile**: vuole il metodo e i limiti.

## 8.2 La struttura

1. **Sintesi**: cosa è, cosa fa, quanto è grave, cosa fare.
2. **Identificazione del campione**: nome, dimensioni, hash, tipo, data e origine.
3. **Metodo e ambiente**: strumenti e limiti dell'analisi.
4. **Analisi statica**: risultati.
5. **Analisi dinamica**: comportamento osservato.
6. **Indicatori di compromissione** e **tecniche ATT&CK**.
7. **Raccomandazioni**: contenimento, eliminazione, prevenzione.
8. **Regole di rilevamento** (YARA, Sigma).
9. **Limiti e domande aperte**.

## 8.3 Buone abitudini

- separa **fatti osservati** da **ipotesi**;
- dichiara il **livello di confidenza**;
- non pubblicare indicatori che rimandano a dati personali o del cliente;
- **ripulisci** gli estratti da dati sensibili;
- indica la **data**: gli indicatori cambiano;
- se condividi il rapporto, usa un protocollo di classificazione (per esempio TLP) per indicare con chi può essere condiviso.

## 8.4 Esercizio pratico

Compila un **rapporto in miniatura** per il file di prova del capitolo 5, usando lo scheletro del paragrafo 8.2. Crea `rapporto_prova.md` e scrivi: sintesi (due righe), identificazione (nome, dimensione, SHA-256 ricavato con `sha256sum`), metodo, analisi statica (cosa ha mostrato `file` e `strings`), IoC (l'hash e le stringhe caratteristiche), regola YARA allegata e limiti (cosa la regola **non** vede). Indica la classificazione TLP che useresti se lo condividessi.

## Verifica del capitolo

1. Per chi si scrive un rapporto di analisi?
2. Cosa contiene l'identificazione di un campione?
3. Perché si separano fatti e ipotesi?
4. Cos'è il livello di confidenza?
5. A cosa serve il protocollo TLP?

# Capitolo 9: Carriera nell'analisi del malware

**e nella risposta**

## Obiettivo del capitolo

Alla fine di questo capitolo conoscerai i ruoli, le competenze e i passi per proseguire, con attenzione agli aspetti etici.

## 9.1 I ruoli

- **Analista malware** e **ricercatore di minacce**.
- **Incident responder** e **analista forense**.
- **Ingegnere del rilevamento**: trasforma ciò che si impara dall'analisi in regole.
- **Analista di threat intelligence**.
- **Analista SOC** (Libro 7), spesso il punto di partenza.

## 9.2 Le competenze

Sistemi operativi (Windows e Linux), reti, programmazione (Python, e col tempo C e assembly per l'analisi approfondita), lettura di documentazione, pazienza e metodo, scrittura. L'**analisi inversa** (reverse engineering) è il livello più avanzato: richiede mesi di studio costante, con strumenti gratuiti come **Ghidra**, ma si costruisce sulle basi di questo libro.

## 9.3 Un percorso realistico

1. consolida le basi (Libri 1-7);
2. fai pratica con casi guidati su piattaforme didattiche (per esempio le stanze sul malware di TryHackMe, CyberDefenders, Blue Team Labs);
3. impara YARA e Sigma e scrivi regole tue;
4. studia il formato PE e le basi di assembly;
5. leggi i rapporti pubblici delle aziende di sicurezza e dei CERT e prova a **riassumerli** con parole tue;
6. **specializzati** e, se vuoi, valuta certificazioni mirate (per esempio le GIAC di analisi malware, di costo elevato) dopo aver costruito esperienza.

## 9.4 Etica

L'analista di malware lavora con materiale pericoloso e con informazioni sensibili. I principi del Libro 6 valgono tutti: non creare né diffondere malware, rispettare la riservatezza, non attaccare, non "provare" campioni su sistemi altrui, praticare la **divulgazione responsabile** (condividere indicatori e analisi con le comunità di difesa, senza fornire istruzioni per replicare il danno).

## 9.5 Esercizio pratico

Scrivi un **piano a sei mesi** per l'area che preferisci tra analisi del malware, risposta agli incidenti e ingegneria del rilevamento: obiettivi mensili, risorse gratuite, un prodotto da pubblicare nel tuo portfolio (un rapporto di analisi su un caso didattico, una regola YARA o Sigma spiegata, un riassunto di un rapporto pubblico). Scrivi anche tre regole etiche personali per questo lavoro.

## Verifica del capitolo

1. Quali ruoli esistono in quest'area?
2. Cos'è l'analisi inversa e perché è un livello avanzato?
3. Perché leggere e riassumere i rapporti pubblici aiuta a imparare?
4. Qual è il confine etico principale del lavoro?
5. Cosa significa condividere analisi in modo responsabile?

# Capitolo 10: Mettere insieme tutto

## Obiettivo del capitolo

Alla fine di questo capitolo avrai ripercorso l'intero ciclo di un'indagine su un campione, dal sospetto al rapporto, usando i materiali del libro.

## 10.1 Il ciclo completo

1. **Sospetto**: un avviso, una segnalazione di un utente, un file trovato (Libro 7).
2. **Contenimento** del sistema interessato, senza distruggere le prove.
3. **Acquisizione** del campione in modo sicuro e con catena di custodia.
4. **Laboratorio isolato** e snapshot (capitolo 2).
5. **Analisi statica**: tipo, hash, stringhe, struttura (capitolo 3).
6. **Reputazione dell'hash** su database pubblici, senza caricare dati riservati.
7. **Analisi dinamica o sandbox**, se opportuna (capitolo 4).
8. **Indicatori e comportamenti**, con ATT&CK (capitolo 5).
9. **Regole di rilevamento** e verifica sui falsi positivi.
10. **Rapporto** e raccomandazioni (capitolo 8).
11. **Lezioni apprese** e miglioramenti (Libro 7, capitolo 7).

## 10.2 Gli errori più comuni

- eseguire un campione nel posto sbagliato;
- fidarsi di un solo strumento o di un solo indicatore;
- dimenticare di documentare i passaggi;
- caricare su servizi pubblici materiale riservato;
- concludere "pulito" perché la sandbox non ha mostrato nulla;
- non correggere la causa (la vulnerabilità o la cattiva pratica) dopo la pulizia.

## 10.3 Esercizio pratico

Esegui un **caso completo di prova** con materiale innocuo. Riprendi `prova.sample` e la regola YARA del capitolo 5 e:

1. scrivi una scheda di **incidente** immaginaria (Libro 7, capitolo 7) in cui "un dipendente ha trovato questo file";
2. documenta l'analisi statica con `file`, `sha256sum`, `strings`;
3. cerca nel quaderno gli **indicatori** da condividere;

4. verifica la regola YARA su `prova.sample` e su `/bin`;
5. scrivi il **rapporto** con lo schema del capitolo 8;
6. elenca tre **lezioni apprese** e due modifiche di prevenzione.

Rileggi il tutto come se fossi un collega che non conosce il caso: è comprensibile?

## Verifica del capitolo

1. In quali passi si divide un'indagine su un campione?
2. Perché si contiene il sistema prima di acquisire il campione?
3. Perché non basta uno strumento solo?
4. Quali errori vanno evitati nella gestione del campione?
5. Perché dopo la pulizia bisogna correggere la causa?

## Conclusione del Libro 8

Hai imparato a trattare il malware come materiale da studiare con metodo e prudenza: un laboratorio isolato, analisi statica e dinamica, indicatori, regole YARA, rapporti e carriera, sempre da una prospettiva difensiva. La competenza vera si costruisce con casi guidati e con la pazienza di rileggere e di documentare.

Il passo successivo è il Libro 9, **Crittografia**: come funzionano davvero cifratura, firme digitali, certificati e protocolli come TLS, con esperimenti pratici e senza matematica pesante.
