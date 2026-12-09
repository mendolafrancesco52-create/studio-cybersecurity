# Capitolo 1: Cos'è la sicurezza informatica

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa significa "sicurezza informatica", conoscerai i tre obiettivi fondamentali (riservatezza, integrità, disponibilità), distinguerai asset, minacce e vulnerabilità, e capirai perché la difesa si costruisce a strati.

## 1.1 Dai Libri 1 e 2 al Libro 3

Nel Libro 1 hai imparato come comunicano i dispositivi. Nel Libro 2 hai imparato a usare Linux dalla riga di comando. Ora puoi iniziare a rispondere alla domanda centrale di questo percorso: **come si protegge tutto questo?**

Questo libro costruisce il vocabolario e i concetti su cui si basa ogni attività di sicurezza. Non servono strumenti avanzati: servono idee chiare. I libri successivi le useranno per analizzare traffico, applicazioni e attacchi.

## 1.2 Cos'è la sicurezza informatica

La **sicurezza informatica** (in inglese cybersecurity) è l'insieme di pratiche, strumenti e regole che servono a proteggere sistemi, reti e dati da accessi non autorizzati, danni e interruzioni.

Non è un prodotto che si compra, e non esiste un sistema sicuro al 100%. L'obiettivo realistico è rendere un attacco **più difficile, più costoso e più visibile** per chi attacca, e ridurre i danni quando qualcosa va storto.

## 1.3 La triade CIA

Tre obiettivi guidano quasi ogni scelta di sicurezza. Si chiamano **triade CIA**, dalle iniziali inglesi.

- **Riservatezza** (Confidentiality): solo le persone autorizzate possono vedere i dati. Esempio: nessuno deve leggere le tue email.
- **Integrità** (Integrity): i dati non vengono modificati in modo non autorizzato. Esempio: l'importo di un bonifico non deve poter essere cambiato durante il trasferimento.
- **Disponibilità** (Availability): sistemi e dati sono accessibili quando servono. Esempio: il sito di una banca non deve restare irraggiungibile.

Un'analogia: pensa a una cassaforte in banca. La riservatezza è la serratura, l'integrità è la garanzia che nessuno abbia cambiato il contenuto, la disponibilità è il fatto che puoi aprirla quando ti serve.

Le tre proprietà possono entrare in conflitto: più rendi un sistema blindato (riservatezza), più rischi di renderlo scomodo da usare (disponibilità). La sicurezza è sempre un equilibrio.

## 1.4 Il vocabolario di base

Quattro parole ricorrono continuamente e vanno distinte con precisione:

- **Asset**: ciò che vale la pena proteggere. Un dato, un computer, un account, un servizio, la reputazione.
- **Minaccia**: qualcosa che può causare un danno, come un criminale, un malware, un errore umano o un incendio.
- **Vulnerabilità**: un punto debole che la minaccia può sfruttare, come una password debole, un software non aggiornato o una porta lasciata aperta.
- **Rischio**: la probabilità che una minaccia sfrutti una vulnerabilità, moltiplicata per l'impatto del danno.

Un esempio: la tua rete Wi-Fi di casa è un asset. Un vicino curioso è una minaccia. Una password lasciata quella predefinita del router è una vulnerabilità. Il rischio è che il vicino entri nella rete e veda i tuoi dispositivi.

## 1.5 Chi attacca e perché

Gli attori hanno obiettivi molto diversi:

- **Criminali informatici**, motivati dal denaro: ransomware, frodi, furto di credenziali;
- **Attacchi opportunistici**: automatismi che provano le stesse porte e le stesse password su milioni di sistemi, senza scegliere un bersaglio preciso;
- **Insider**: persone interne all'organizzazione, per cattiva volontà o per errore;
- **Attori statali**: gruppi con molte risorse, interessati allo spionaggio o al sabotaggio;
- **Attivisti**: che attaccano per ragioni ideologiche.

Una verità importante: la maggior parte degli incidenti non nasce da attacchi sofisticati, ma da errori semplici come password deboli, aggiornamenti mancanti e clic su un link falso.

## 1.6 La difesa a strati

Nessuna singola protezione basta. Per questo si usa la **difesa in profondità** (defense in depth): più livelli di protezione, in modo che se uno cede, gli altri limitano il danno.

Un'analogia: un castello medievale ha fossato, mura, torri, guardie e una cassaforte interna. Per la tua rete domestica gli strati sono: password robusta sul router, Wi-Fi cifrato, firewall, sistema aggiornato, antivirus, backup. Li hai già incontrati nei Libri 1 e 2.

I principali tipi di controlli sono:

- **Fisici**: serrature, accesso agli ambienti;
- **Tecnici**: firewall, cifratura, antivirus, autenticazione;
- **Organizzativi**: regole, formazione, procedure.

## 1.7 Esercizio pratico

Prendi un foglio e scegli un asset personale, per esempio il tuo account email. Rispondi per iscritto:

1. Quali dati contiene e perché sono importanti per te?
2. Quali minacce lo riguardano? Indicane almeno tre.
3. Quali vulnerabilità potrebbero rendere possibile un danno?
4. Quale proprietà della triade CIA sarebbe compromessa in ciascun caso?
5. Quali strati di difesa hai già attivato?

Poi apri Ubuntu e verifica a che punto è il tuo sistema con questi comandi del Libro 2:

```
 sudo apt update
 apt list --upgradable
 sudo ufw status
```

Annota: ci sono aggiornamenti da installare? Il firewall è attivo?

## Verifica del capitolo

1. Cosa significano le lettere della triade CIA?
2. Qual è la differenza tra minaccia e vulnerabilità?
3. Come si calcola, in modo semplice, il rischio?
4. Cos'è la difesa in profondità?
5. Perché la maggior parte degli incidenti nasce da errori semplici?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 2.

# Capitolo 2: La gestione del rischio

## Obiettivo del capitolo

Alla fine di questo capitolo saprai valutare un rischio in modo ordinato, scegliere come trattarlo e costruire un semplice registro dei rischi. È il metodo che permette di decidere dove investire tempo e denaro, invece di proteggere tutto allo stesso modo.

## 2.1 Perché serve un metodo

Non puoi proteggere ogni cosa da ogni minaccia: il tempo e le risorse sono limitati. La **gestione del rischio** serve a rispondere a tre domande: cosa può andare storto, quanto è grave e cosa conviene fare. Un professionista della sicurezza non lavora a sensazione, ma sulla base di una valutazione.

## 2.2 Le fasi della gestione del rischio

1. **Identificare gli asset**: cosa devo proteggere?
2. **Identificare minacce e vulnerabilità**: cosa potrebbe colpirlo, e dove sono i punti deboli?
3. **Valutare il rischio**: quanto è probabile e quanto sarebbe grave?
4. **Trattare il rischio**: quali azioni scelgo?
5. **Monitorare e rivedere**: la situazione è cambiata?

## 2.3 Valutare il rischio: probabilità e impatto

Per ogni rischio si stimano due valori:

- **Probabilità**: quanto è probabile che accada (bassa, media, alta);
- **Impatto**: quanto sarebbe grave (basso, medio, alto).

Combinandoli si ottiene il livello di rischio. Una tabella semplice è sufficiente:

- probabilità alta e impatto alto: rischio **critico**, da trattare subito;
- uno alto e uno medio: rischio **alto**;
- entrambi medi, o uno alto e uno basso: rischio **medio**;
- entrambi bassi: rischio **basso**.

Un esempio: perdere il laptop con i dati non cifrati ha probabilità media e impatto alto, quindi è un rischio alto. Un meteorite che colpisce il data center ha impatto alto ma probabilità trascurabile, quindi non è una priorità.

Questo tipo di valutazione si chiama **qualitativa**. Esiste anche la valutazione **quantitativa**, che usa cifre in denaro, ma richiede dati precisi e serve soprattutto alle aziende.

## 2.4 Come trattare un rischio

Esistono quattro strategie:

- **Mitigare**: ridurre probabilità o impatto con dei controlli. Esempio: aggiornare il software.
- **Accettare**: decidere consapevolmente di tenere il rischio, perché è basso o ridurlo costa troppo.
- **Trasferire**: spostare il danno su un altro soggetto, per esempio con un'assicurazione o affidando un servizio a un fornitore.
- **Evitare**: eliminare l'attività che genera il rischio. Esempio: smettere di usare un servizio non necessario.

Accettare un rischio non vuol dire ignorarlo: vuol dire **sceglierlo e documentarlo**.

## 2.5 I controlli di sicurezza

I controlli sono le misure con cui si riducono i rischi. Si classificano in due modi complementari.

Per **funzione**:

- **Preventivi**: impediscono che l'incidente accada (password robuste, firewall, permessi);
- **Rilevativi**: scoprono che qualcosa sta accadendo (log, allarmi, monitoraggio);
- **Correttivi**: limitano il danno e ripristinano (backup, piano di risposta agli incidenti).

Per **natura**: fisici, tecnici e organizzativi, come visto nel capitolo 1.

Un buon piano di sicurezza usa tutte e tre le funzioni. Chi si limita a prevenire resta cieco quando qualcuno riesce a entrare.

## 2.6 Il registro dei rischi

Il **registro dei rischi** è un documento semplice, spesso una tabella, in cui si annotano per ogni rischio: l'asset, la minaccia, la vulnerabilità, probabilità, impatto, livello, il trattamento scelto e chi se ne occupa. Si rivede periodicamente.

## 2.7 Esercizio pratico

Costruisci il registro dei rischi della tua rete e dei tuoi dispositivi di casa. Su un foglio traccia una tabella con queste colonne: Asset, Minaccia, Vulnerabilità, Probabilità, Impatto, Livello, Trattamento.

Compila almeno cinque righe. Ecco una riga come esempio:

- Asset: account email; Minaccia: phishing; Vulnerabilità: nessuna autenticazione a due fattori; Probabilità: media; Impatto: alto; Livello: alto; Trattamento: mitigare, attivando il secondo fattore.

Usa il Libro 1 e il Libro 2 per trovare idee: router, Wi-Fi, computer, backup, password, account importanti. Poi ordina le righe dal livello più alto al più basso: l'elenco ottenuto è il tuo **piano di priorità**. Scegli i primi due rischi e scrivi una data entro cui trattarli.

## Verifica del capitolo

1. Quali sono le cinque fasi della gestione del rischio?
2. Quali due valori si stimano per valutare un rischio?
3. Quali sono le quattro strategie di trattamento?
4. Cosa significa "accettare un rischio"?
5. Qual è la differenza tra un controllo preventivo, uno rilevativo e uno correttivo?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 3.

# Capitolo 3: Minacce e malware

## Obiettivo del capitolo

Alla fine di questo capitolo conoscerai i principali tipi di malware, capirai come arrivano su un sistema, quali segnali devono insospettirti e quali difese riducono il rischio. Il capitolo è dedicato alla comprensione e alla difesa: non contiene istruzioni per creare programmi dannosi.

## 3.1 Cos'è il malware

**Malware** (da "malicious software") è qualsiasi programma creato per danneggiare un sistema, rubare dati o ottenere un accesso non autorizzato. Esistono molte famiglie, spesso combinate tra loro.

## 3.2 Le famiglie principali

- **Virus**: si attacca a un file o a un programma e si diffonde quando l'utente lo esegue.
- **Worm**: si propaga da solo attraverso la rete, sfruttando vulnerabilità, senza bisogno che l'utente faccia nulla.
- **Trojan** (cavallo di Troia): si presenta come un programma utile, ma nasconde una funzione dannosa. Come nella storia, entra perché lo si accoglie volontariamente.
- **Ransomware**: cifra i file della vittima e chiede un pagamento per restituire l'accesso. È oggi una delle minacce più costose per aziende e privati.
- **Spyware** e **infostealer**: raccolgono di nascosto dati, password e abitudini dell'utente.
- **Backdoor**: una porta nascosta che permette a chi attacca di rientrare nel sistema quando vuole.
- **Rootkit**: nasconde la presenza di altro malware, anche al sistema operativo.
- **Botnet**: una rete di dispositivi infetti controllati a distanza, usata per inviare spam o per attacchi di sovraccarico (DDoS). Anche telecamere e router di casa possono farne parte.
- **Cryptominer**: usa di nascosto la potenza del tuo computer per generare criptovalute.

## 3.3 Come arriva il malware

I canali più frequenti sono semplici:

- **Allegati e link** nelle email o nei messaggi (vedi il capitolo 4);
- **Software scaricato** da siti non ufficiali, programmi "craccati", falsi aggiornamenti;
- **Vulnerabilità non corrette** nel sistema o nelle applicazioni;
- **Supporti removibili**, come chiavette USB sconosciute;
- **Pubblicità e siti compromessi**;

- **Password deboli** su servizi esposti, come desktop remoto o SSH, che permettono di entrare senza malware.

Collega questo elenco al Libro 1: porte esposte e servizi non necessari, visti nel capitolo 7, sono un esempio di vulnerabilità sfruttabile.

## 3.4 Segnali di un'infezione

Nessun segnale è una prova, ma più segnali insieme meritano attenzione:

- il computer è improvvisamente molto lento, o la ventola gira al massimo senza motivo;
- compaiono programmi o estensioni del browser che non hai installato;
- il browser cambia pagina iniziale o mostra molta pubblicità;
- file che non si aprono o hanno estensioni strane, o un messaggio che chiede un riscatto;
- l'antivirus si disattiva da solo;
- connessioni di rete insolite, che puoi vedere con `netstat` o `ss`.

## 3.5 Come difendersi

- **Aggiorna** sistema operativo e programmi: molte infezioni sfruttano falle già corrette.
- **Scarica software solo da fonti ufficiali** e verificane l'integrità con l'hash (vedi capitolo 6).
- **Usa un antivirus** e tienilo attivo. Windows Sicurezza (Microsoft Defender) è una base valida.
- **Lavora con un account normale**, non come amministratore, come visto nel capitolo 5 del Libro 2.
- **Fai backup regolari**, con almeno una copia scollegata dal computer. È la difesa più efficace contro il ransomware.
- **Non aprire** allegati o link inattesi, anche se sembrano arrivare da conoscenti.
- **Riduci i servizi esposti**: disattiva quelli che non ti servono.

Se sospetti un'infezione, scollega il dispositivo dalla rete, non pagare nessun riscatto senza consultare un esperto, e controlla da un altro dispositivo pulito le password importanti, cambiandole.

## 3.6 Esercizio pratico

In Windows:

1. Apri **Windows Sicurezza**, vai su "Protezione da virus e minacce" e avvia una **scansione rapida**. Annota l'esito.
2. Apri **Gestione attività** (Ctrl+Maiusc+Esc), scheda **Avvio**, e leggi i programmi che partono con il sistema. Riconosci tutti? Cerca online quelli che non conosci.

3. Apri il Prompt dei comandi e digita `netstat -b` come amministratore. Annota i programmi con connessioni attive verso l'esterno.

In Ubuntu verifica l'integrità di un file:

```
 cd ~/laboratorio
 echo "prova integrita" > file_originale.txt
 sha256sum file_originale.txt
 echo "prova integrita!" > file_modificato.txt
 sha256sum file_modificato.txt
```

Confronta i due codici hash: una sola differenza nel contenuto cambia completamente il risultato. Nel capitolo 6 vedremo perché.

## Verifica del capitolo

1. Qual è la differenza tra virus e worm?
2. Cosa fa il ransomware?
3. Cos'è una botnet?
4. Indica tre canali con cui il malware arriva su un computer.
5. Qual è la difesa più efficace contro il ransomware?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 4.

# Capitolo 4: Ingegneria sociale e phishing

## Obiettivo del capitolo

Alla fine di questo capitolo saprai riconoscere i principali tentativi di inganno, capirai perché funzionano anche con persone esperte e avrai un metodo per verificare un messaggio sospetto prima di agire.

## 4.1 L'anello debole

Molti attacchi non violano nessuna tecnologia: convincono una persona a fare qualcosa. L'**ingegneria sociale** è l'insieme delle tecniche che sfruttano la psicologia, e non le vulnerabilità del software, per ottenere informazioni, accessi o denaro.

Funziona perché fa leva su emozioni e abitudini: **urgenza** ("il tuo conto sarà bloccato"), **paura**, **curiosità**, **fiducia nell'autorità** ("sono il tuo responsabile") e **desiderio di aiutare**.

## 4.2 Phishing

Il **phishing** è un messaggio che imita un ente affidabile (banca, corriere, servizio online, azienda) per spingerti a cliccare un link, aprire un allegato o consegnare credenziali. Le varianti più comuni sono:

- **Email phishing**: il messaggio di massa, inviato a migliaia di persone;
- **Spear phishing**: personalizzato su una persona o un'azienda precisa, quindi molto più credibile;
- **Smishing**: via SMS o app di messaggistica, spesso con finti avvisi di pacchi;
- **Vishing**: via telefonata, per esempio un falso operatore della banca;
- **Business Email Compromise**: finte email di un dirigente o di un fornitore che chiedono un bonifico urgente;
- **QR phishing**: un codice QR che porta a un sito falso.

## 4.3 Altre tecniche di inganno

- **Pretexting**: l'attaccante inventa una storia credibile, come un finto tecnico o un finto collega, per ottenere informazioni.
- **Baiting**: lascia un'esca, per esempio una chiavetta USB "dimenticata" in un parcheggio.
- **Tailgating**: entra in un luogo protetto seguendo una persona autorizzata.
- **Quishing e falsi siti di assistenza**: pagine che imitano il servizio clienti di aziende reali.

## 4.4 I segnali di allarme

Nessun segnale singolo è decisivo, ma più segnali insieme sono un forte indizio:

- **Urgenza o minaccia**: "agisci entro un'ora", "account sospeso";

- **Mittente sospetto**: l'indirizzo email non corrisponde al nome, o usa un dominio simile a quello vero (per esempio una lettera cambiata);
- **Link ingannevoli**: il testo dice una cosa, l'indirizzo reale un'altra. Basta posizionare il mouse sul link, senza cliccare, per vederlo;
- **Richiesta di dati sensibili**: password, codici, dati della carta. Nessuna banca li chiede per email;
- **Allegati inattesi**, soprattutto file compressi o con estensioni doppie;
- **Saluto generico**, errori di lingua, loghi di scarsa qualità, anche se i messaggi moderni sono spesso scritti molto bene;
- **Richiesta di segretezza** o di saltare le procedure normali.

## 4.5 Un metodo in quattro passi

Quando ricevi un messaggio che chiede un'azione:

1. **Fermati**: l'urgenza è il trucco principale. Nessuna conseguenza reale arriva davvero in cinque minuti.
2. **Verifica il canale**: non rispondere al messaggio. Contatta l'ente usando un numero o un sito che conosci già, scrivendo tu l'indirizzo nel browser.
3. **Ispeziona**: controlla mittente, indirizzo reale dei link e allegati senza aprirli.
4. **Segnala**: elimina il messaggio e, se è il caso, segnalalo al provider o al responsabile della sicurezza.

Se pensi di aver già inserito delle credenziali, **cambia subito la password** da un sito che apri tu, attiva il secondo fattore e controlla gli accessi recenti all'account.

## 4.6 Esercizio pratico

Analizza questo messaggio inventato:

- Mittente: assistenza@banca-sicura-clienti.com
- Oggetto: URGENTE - Il tuo conto verrà sospeso entro 24 ore
- Testo: "Gentile cliente, abbiamo rilevato un accesso sospetto. Per evitare la sospensione definitiva clicca qui e conferma la tua password e il codice ricevuto via SMS."

Su un foglio rispondi:

1. Quanti segnali di allarme riesci a identificare? Elencali.
2. Perché la richiesta del codice ricevuto via SMS è particolarmente grave?
3. Cosa faresti, in ordine, seguendo il metodo dei quattro passi?

Poi metti in pratica un controllo tecnico. Nel Libro 1 hai usato `nslookup`; ora in Ubuntu osserva a chi appartiene un dominio e dove porta un link, senza aprirlo nel browser:

```
 curl -sI https://www.wikipedia.org | head -n 5
 dig www.wikipedia.org +short
```

Nota che un sito falso può avere un indirizzo IP perfettamente normale: il controllo tecnico da solo non basta, serve sempre il ragionamento.

## Verifica del capitolo

1. Cos'è l'ingegneria sociale?
2. Qual è la differenza tra phishing e spear phishing?
3. Quali leve psicologiche sfrutta più spesso un attaccante?
4. Quali sono i quattro passi del metodo per verificare un messaggio sospetto?
5. Cosa fai se hai già inserito la password in un sito sospetto?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 5.

# Capitolo 5: Autenticazione e password

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come funziona l'autenticazione, perché le password vengono salvate come hash, come si attaccano le password e quali pratiche ti proteggono davvero: gestore di password, autenticazione a più fattori e passkey.

## 5.1 Autenticazione, autorizzazione, identità

Tre concetti che spesso si confondono:

- **Identificazione**: dichiarare chi sei (il nome utente);
- **Autenticazione**: dimostrare di essere chi dici di essere (la password);
- **Autorizzazione**: stabilire cosa ti è permesso fare una volta autenticato (i permessi che hai visto nel Libro 2).

## 5.2 I fattori di autenticazione

Un fattore è un tipo di prova. Ne esistono tre categorie principali:

- **Qualcosa che sai**: password, PIN;
- **Qualcosa che hai**: telefono, chiave di sicurezza fisica, smart card;
- **Qualcosa che sei**: impronta digitale, riconoscimento del volto.

L'**autenticazione a più fattori** (MFA) richiede almeno due categorie diverse. Anche se la password viene rubata, l'attaccante non ha il secondo fattore. Due password non sono due fattori, perché sono entrambe "qualcosa che sai".

I secondi fattori più comuni:

- **Codici temporanei** (app di autenticazione): sicuri, cambiano ogni 30 secondi circa;
- **Chiavi di sicurezza fisiche** e **passkey**: i più robusti, perché resistono anche al phishing;
- **SMS**: meglio di niente, ma più debole, perché i messaggi possono essere intercettati o il numero clonato.

## 5.3 Come si salvano le password

Un sistema serio **non salva la tua password**. Salva il suo **hash**: il risultato di una funzione matematica a senso unico che trasforma il testo in una stringa di lunghezza fissa. Dall'hash non si può risalire alla password, ma se inserisci la stessa password ottieni lo stesso hash, quindi il sistema può confrontarli.

Due accorgimenti rendono l'hash più sicuro:

- il **salt**: un valore casuale aggiunto a ogni password prima dell'hash, così due utenti con la stessa password hanno hash diversi e le tabelle precalcolate non servono;

- una funzione **lenta e progettata per le password**, come bcrypt, scrypt o Argon2, che rende costoso provare milioni di tentativi.

Nel Libro 2 hai visto `/etc/shadow`: contiene proprio gli hash delle password di Linux. Il prefisso di ciascun hash, come `$y$` o `$6$`, indica l'algoritmo usato.

## 5.4 Come si attaccano le password

- **Forza bruta**: si provano tutte le combinazioni possibili.
- **Attacco a dizionario**: si provano parole comuni e password note, con le loro varianti.
- **Credential stuffing**: si riutilizzano su altri siti le coppie utente-password rubate da un sito violato. Funziona perché molte persone usano la stessa password dappertutto.
- **Password spraying**: si prova una sola password comune su moltissimi account, per evitare i blocchi.
- **Phishing** e **infostealer**: si ottiene la password direttamente dall'utente o dal suo computer.

Il punto debole principale non è la complessità, ma il **riutilizzo**.

## 5.5 Password robuste, in pratica

Le regole moderne sono diverse da quelle di una volta:

- La **lunghezza** conta più della complessità. Una frase di quattro o cinque parole casuali, lunga e facile da ricordare, è più robusta di una breve piena di simboli.
- Ogni servizio deve avere una **password diversa**. Se una viene rubata, le altre restano al sicuro.
- Evita informazioni personali (date, nomi, animali) e sostituzioni prevedibili come "a" con "@".
- Usa un **gestore di password**: genera e ricorda password uniche e lunghe, e ti fa ricordare una sola password principale, che deve essere molto robusta.
- Attiva sempre la **MFA** sugli account importanti: email, banca, servizi di lavoro, social.
- Controlla se i tuoi dati sono comparsi in violazioni note, con servizi come Have I Been Pwned (haveibeenpwned.com).

## 5.6 Esercizio pratico

In Ubuntu osserva come si comporta una funzione hash:

```
 echo -n "password" | sha256sum
 echo -n "Password" | sha256sum
 echo -n "password1" | sha256sum
```

Le tre stringhe sono quasi uguali, ma gli hash sono completamente diversi. Nota anche che l'hash ha sempre la stessa lunghezza. Questo comando è solo una dimostrazione: SHA-256 da solo non è adatto a proteggere le password, per le ragioni del paragrafo 5.3.

Genera una password casuale lunga:

```
 openssl rand -base64 18
```

Confronta con un hash di Linux, osservando i permessi e il prefisso:

```
 sudo head -n 3 /etc/shadow
```

Non mostrare né condividere mai queste righe fuori dal tuo computer. Guarda solo il prefisso tra i simboli `$` all'inizio del campo della password.

Infine, in Windows o sul telefono:

1. Controlla che gli account email e banca abbiano la MFA attiva. Se non è così, attivala oggi.
2. Visita haveibeenpwned.com e verifica il tuo indirizzo email.
3. Valuta di installare un gestore di password: scegli uno affidabile e leggi prima le recensioni.

## Verifica del capitolo

1. Qual è la differenza tra autenticazione e autorizzazione?
2. Quali sono i tre tipi di fattore di autenticazione?
3. Perché un sistema salva l'hash e non la password?
4. Cos'è il credential stuffing, e perché la password riutilizzata è un rischio?
5. Perché una frase lunga è di solito più robusta di una password corta piena di simboli?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 6.

# Capitolo 6: Crittografia di base

## Obiettivo del capitolo

Alla fine di questo capitolo saprai distinguere cifratura simmetrica, asimmetrica e hash, capirai cosa sono le firme digitali e perché codifica, cifratura e hashing sono cose diverse. Proverai ogni concetto con comandi reali.

## 6.1 A cosa serve la crittografia

La **crittografia** trasforma le informazioni in modo che solo chi ha la chiave giusta possa leggerle o verificarle. Contribuisce a tutti e tre gli obiettivi della triade CIA: protegge la riservatezza con la cifratura, l'integrità con gli hash e le firme, e permette di verificare l'identità di chi comunica.

Un principio importante: la sicurezza di un sistema cifrato deve dipendere dalla **segretezza della chiave**, non dalla segretezza dell'algoritmo. Gli algoritmi sicuri sono pubblici e studiati da anni da migliaia di esperti. Inventare un algoritmo "segreto" è un errore tipico.

## 6.2 Cifratura simmetrica

Nella **cifratura simmetrica** la stessa chiave serve a cifrare e a decifrare. Un'analogia: un lucchetto di cui esiste una sola chiave, che hanno sia chi chiude sia chi apre.

Il vantaggio è la velocità, per questo si usa per cifrare grandi quantità di dati (dischi, file, traffico di rete). Lo svantaggio è che le due parti devono prima scambiarsi la chiave in modo sicuro.

L'algoritmo più diffuso è **AES**, con chiavi da 128 o 256 bit.

## 6.3 Cifratura asimmetrica

Nella **cifratura asimmetrica** esiste una **coppia di chiavi**: una **pubblica**, che si può distribuire liberamente, e una **privata**, che resta segreta. Quello che si cifra con una si decifra solo con l'altra.

Analogia: una cassetta della posta. Chiunque può imbucare una lettera (usa la chiave pubblica), ma solo il proprietario ha la chiave per aprirla (la chiave privata).

È più lenta della simmetrica, ma risolve il problema dello scambio delle chiavi. Gli algoritmi più noti sono **RSA** e quelli a curve ellittiche, come **Ed25519**, che hai già incontrato creando la chiave SSH nel Libro 2.

Nella pratica si usa un approccio **ibrido**: la cifratura asimmetrica serve a stabilire in modo sicuro una chiave, e poi quella simmetrica protegge i dati. È ciò che fa HTTPS (capitolo 7).

## 6.4 Hash: l'impronta digitale dei dati

Una **funzione di hash** trasforma qualsiasi dato, di qualunque lunghezza, in una stringa di lunghezza fissa chiamata hash o digest. Ha queste proprietà:

- lo stesso dato dà sempre lo stesso hash;
- una modifica minima dà un hash completamente diverso;
- non si può risalire al dato partendo dall'hash (è **a senso unico**);
- è praticamente impossibile trovare due dati diversi con lo stesso hash.

Serve a verificare l'**integrità**: se l'hash di un file scaricato coincide con quello pubblicato dal produttore, il file non è stato alterato. Serve anche a conservare le password, come hai visto nel capitolo 5.

Gli algoritmi MD5 e SHA-1 sono oggi considerati insicuri per usi di sicurezza, perché si sono trovate collisioni. Si usa **SHA-256** o superiori.

## 6.5 Firme digitali

Una **firma digitale** dimostra chi ha prodotto un dato e che non è stato modificato. Funziona al contrario della cifratura: si firma con la chiave **privata** e chiunque può verificare con la chiave **pubblica**.

È ciò che permette ad `apt` di controllare che i pacchetti vengano davvero da Ubuntu e non siano stati alterati (capitolo 8 del Libro 2).

## 6.6 Tre cose da non confondere

- **Codifica** (encoding), come Base64: cambia il formato dei dati per trasmetterli o archiviarli. **Non protegge nulla**: chiunque può riportarli alla forma originale senza chiave.
- **Cifratura**: protegge la riservatezza ed è reversibile **con la chiave**.
- **Hashing**: produce un'impronta a senso unico, non reversibile.

Un errore frequente è pensare che un testo in Base64 sia "criptato". Non lo è.

## 6.7 Esercizio pratico

Prova gli hash. Nota come cambia completamente il risultato con una piccola modifica:

```
 echo "ciao" | sha256sum
 echo "Ciao" | sha256sum
```

Verifica l'integrità di un file:

```
 cd ~/laboratorio
 echo "Documento importante" > doc.txt
 sha256sum doc.txt > doc.sha256
 sha256sum -c doc.sha256
 echo "modificato" >> doc.txt
 sha256sum -c doc.sha256
```

La prima verifica risponde OK, la seconda segnala un errore: l'integrità è stata violata.

Prova la codifica e osserva che non protegge nulla:

```
 echo "password123" | base64
 echo "cGFzc3dvcmQxMjMK" | base64 -d
```

Infine prova la cifratura simmetrica con OpenSSL (a scopo didattico):

```
 echo "messaggio segreto" > segreto.txt
 openssl enc -aes-256-cbc -pbkdf2 -salt -in segreto.txt -out segreto.enc
 file segreto.enc
 openssl enc -d -aes-256-cbc -pbkdf2 -in segreto.enc -out segreto_dec.txt
 cat segreto_dec.txt
```

Ti verrà chiesta una password per cifrare e poi la stessa per decifrare. Prova a inserire una password sbagliata nell'ultimo passo e osserva l'errore. Per uso reale, strumenti come GnuPG sono più adatti.

## Verifica del capitolo

1. Qual è la differenza tra cifratura simmetrica e asimmetrica?
2. Perché la chiave privata non va mai condivisa?
3. Quali proprietà deve avere una funzione di hash?
4. Perché Base64 non è una forma di cifratura?
5. Come si può usare un hash per verificare l'integrità di un file scaricato?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 7.

# Capitolo 7: HTTPS, TLS e certificati

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa succede quando un sito usa HTTPS, cos'è un certificato, chi sono le autorità di certificazione, e come ispezionare una connessione sicura dal terminale. È il capitolo in cui la crittografia incontra le reti del Libro 1.

## 7.1 Il problema di HTTP

Nel capitolo 7 del Libro 1 hai visto che la porta 80 è HTTP, cioè navigazione **non cifrata**. Su HTTP chiunque si trovi sul percorso dei dati (un Wi-Fi pubblico, un router compromesso) può leggere e modificare ciò che passa: password, cookie, contenuto delle pagine. È il classico scenario dell'attacco man-in-the-middle.

**HTTPS** è HTTP dentro un canale protetto da **TLS** (Transport Layer Security), sulla porta 443. TLS è il successore di SSL: si parla ancora di "certificato SSL", ma i protocolli SSL sono obsoleti. Oggi si usa TLS 1.2 e soprattutto **TLS 1.3**.

## 7.2 Cosa garantisce TLS

- **Riservatezza**: i dati sono cifrati, chi intercetta vede solo dati illeggibili.
- **Integrità**: ogni modifica durante il percorso viene rilevata.
- **Autenticazione del server**: il browser verifica di parlare davvero con il sito richiesto e non con un impostore.

TLS non garantisce che il sito sia **onesto**: un sito di phishing può avere un certificato valido. Il lucchetto nel browser dice che la connessione è protetta e che il dominio corrisponde, non che il sito sia affidabile.

## 7.3 Come funziona, in breve

Quando il browser si collega a un sito in HTTPS, avviene una procedura iniziale detta **handshake**, subito dopo l'handshake TCP che hai visto nel capitolo 6 del Libro 1:

1. Il browser dice quali versioni e quali algoritmi di cifratura supporta.
2. Il server risponde con la scelta fatta e invia il proprio **certificato**.
3. Il browser verifica il certificato (vedi sotto).
4. Le due parti usano la cifratura asimmetrica per concordare una **chiave condivisa**.
5. Da quel momento tutta la comunicazione è cifrata con la chiave condivisa, in modo simmetrico, quindi veloce.

È l'approccio ibrido del capitolo 6: asimmetrica per stabilire la chiave, simmetrica per proteggere i dati.

## 7.4 Il certificato

Un **certificato digitale** è un documento che lega un dominio (per esempio `www.example.com`) a una chiave pubblica. Contiene, tra l'altro:

- il nome del dominio (soggetto);
- la chiave pubblica del sito;
- chi lo ha emesso;
- le date di validità;
- la **firma digitale** dell'emittente.

Il browser non conosce tutti i siti del mondo. Si fida però di un elenco di **autorità di certificazione** (CA), organizzazioni che verificano chi richiede un certificato e lo firmano. È la **catena di fiducia**: il certificato del sito è firmato da una CA intermedia, che è firmata da una CA radice che il sistema operativo o il browser già considerano affidabile. L'insieme di regole e di organizzazioni che gestisce tutto questo si chiama **PKI** (Public Key Infrastructure).

Esistono CA gratuite, come **Let's Encrypt**, che hanno reso HTTPS accessibile a chiunque.

## 7.5 Quando il certificato non va bene

Il browser mostra un avviso se il certificato:

- è **scaduto**;
- è emesso per un **dominio diverso** da quello visitato;
- non è firmato da una CA di cui il sistema si fida (per esempio è **autofirmato**);
- è stato **revocato**.

Non ignorare mai questi avvisi su siti importanti. In una rete sotto attacco, possono essere il segnale di un tentativo di intercettazione.

## 7.6 Esercizio pratico

Guarda un certificato reale dal terminale:

```
 openssl s_client -connect www.wikipedia.org:443 \
   -servername www.wikipedia.org </dev/null 2>/dev/null \
   | openssl x509 -noout -subject -issuer -dates
```

Le barre inverse `\` alla fine di una riga indicano che il comando continua sulla riga successiva: puoi anche scriverlo tutto su una riga. Il comando si collega al sito, scarica il certificato e ne mostra soggetto, emittente e date di validità. Annota chi lo ha emesso e fino a quando è valido.

Poi osserva la versione di TLS usata. Se `curl` non è installato, installalo con `sudo apt` `install curl`.

```
 curl -vI https://www.wikipedia.org 2>&1 \
   | grep -E "TLSv|subject:|issuer:|expire date"
```

Confronta con una richiesta non cifrata:

```
 curl -I http://example.com
```

Infine, in Windows, apri Wireshark (Libro 1, capitolo 9). Avvia la cattura, visita un sito in HTTPS e applica il filtro `tls.handshake.type == 1`. Vedrai il primo messaggio dell'handshake. Osserva che il contenuto successivo è illeggibile.

## Verifica del capitolo

1. Qual è la differenza principale tra HTTP e HTTPS?
2. Cosa garantisce TLS e cosa non garantisce?
3. Perché l'handshake usa sia la cifratura asimmetrica sia quella simmetrica?
4. Cos'è una autorità di certificazione?
5. Fai un esempio di motivo per cui il browser mostra un avviso sul certificato.

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 8.

# Capitolo 8: Vulnerabilità e aggiornamenti

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è una vulnerabilità, come vengono catalogate (CVE e CVSS), cos'è uno zero-day, e perché l'aggiornamento tempestivo è una delle difese più efficaci.

## 8.1 Cos'è una vulnerabilità

Un software è scritto da persone, quindi contiene errori. Alcuni errori permettono di fare cose non previste dagli autori, come leggere dati riservati o eseguire comandi. Questi difetti sono le **vulnerabilità**.

Possono essere di tre tipi principali:

- **nel software**: errori di programmazione, come in un programma o in una libreria;
- **nella configurazione**: impostazioni sbagliate, come password predefinite, permessi `777` o servizi inutili esposti;
- **nelle persone e nei processi**: mancanza di formazione, procedure deboli.

## 8.2 CVE: dare un nome alle vulnerabilità

Per parlare della stessa vulnerabilità in tutto il mondo esiste il sistema **CVE** (Common Vulnerabilities and Exposures). Ogni vulnerabilità pubblica riceve un identificativo con questo formato:

```
 CVE-ANNO-NUMERO
```

Alcuni esempi molto noti:

- **CVE-2014-0160 (Heartbleed)**: un difetto della libreria OpenSSL che permetteva di leggere parti della memoria di un server.
- **CVE-2017-0144 (EternalBlue)**: una vulnerabilità del protocollo SMB di Windows, sfruttata dal ransomware WannaCry.
- **CVE-2021-44228 (Log4Shell)**: un difetto della libreria Java Log4j che permetteva di eseguire codice da remoto.

Questi tre casi hanno in comune una cosa: la correzione esisteva già, ma moltissimi sistemi non erano stati aggiornati in tempo.

## 8.3 CVSS: quanto è grave

Per valutare la gravità si usa il **CVSS** (Common Vulnerability Scoring System), un punteggio da 0 a 10:

- **0,1 - 3,9**: bassa;

- **4,0 - 6,9**: media;
- **7,0 - 8,9**: alta;
- **9,0 - 10**: critica.

Il punteggio considera, per esempio, se l'attacco si può fare da remoto, se serve un account, e quanto danno provoca. Non basta da solo per decidere la priorità: una vulnerabilità media in un server esposto a Internet può essere più urgente di una critica in un computer isolato. Ritroverai qui il ragionamento su probabilità e impatto del capitolo 2.

Le banche dati pubbliche dove consultare le vulnerabilità sono il sito **nvd.nist.gov** (National Vulnerability Database) e **cve.org**.

## 8.4 Zero-day e patch

Una **patch** è un aggiornamento che corregge una vulnerabilità. Una **zero-day** è una vulnerabilità sconosciuta al produttore, o per cui non esiste ancora la correzione: gli sviluppatori hanno avuto "zero giorni" per rimediare. Sono rare e preziose per gli attaccanti. La grande maggioranza degli attacchi, però, sfrutta vulnerabilità **già note e già corrette**.

Il ciclo di vita di una vulnerabilità è:

1. viene scoperta;
2. viene segnalata al produttore (**divulgazione responsabile**);
3. il produttore prepara la patch;
4. viene pubblicato l'identificativo CVE e la correzione;
5. gli utenti applicano l'aggiornamento.

Il periodo più rischioso è quello tra la pubblicazione e l'applicazione della patch da parte degli utenti.

## 8.5 La gestione delle patch

Aggiornare sembra banale, ma in pratica richiede un metodo:

- **Sapere cosa hai**: non puoi aggiornare ciò che non conosci. Un elenco dei programmi installati è il punto di partenza.
- **Aggiornare con regolarità**: sistema operativo, browser, programmi, firmware del router.
- **Dare priorità**: prima i sistemi esposti a Internet e le vulnerabilità gravi o già sfruttate.
- **Testare quando serve**: in aziende e server, un aggiornamento va provato prima per non rompere i servizi.
- **Togliere ciò che non serve**: un programma che non esiste non può avere vulnerabilità.

## 8.6 Esercizio pratico

In Ubuntu controlla lo stato degli aggiornamenti e la versione di un componente di sicurezza:

```
 sudo apt update
 apt list --upgradable
 openssl version
 apt list --installed 2>/dev/null | wc -l
```

Annota quanti pacchetti risultano aggiornabili e quanti sono installati in totale.

Poi consulta una vulnerabilità reale. Apri nvd.nist.gov e cerca **CVE-2014-0160**. Leggi la descrizione, il punteggio CVSS e la data di pubblicazione. Rispondi per iscritto:

1. Quale punteggio e quale gravità ha?
2. Quale software colpisce?
3. Esiste una versione corretta?

Infine, sul tuo router (Libro 1, capitolo 8) cerca nella pagina di configurazione la versione del firmware e controlla se è disponibile un aggiornamento.

## Verifica del capitolo

1. Cos'è una vulnerabilità? Fai un esempio di configurazione sbagliata.
2. Cosa indica un identificativo CVE?
3. Quale punteggio CVSS indica una gravità critica?
4. Cos'è una zero-day?
5. Perché molti attacchi riescono anche se la patch esiste già?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 9.

# Capitolo 9: Hardening e sicurezza di rete

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è l'hardening, come ridurre la superficie d'attacco di un sistema Linux, e quali strumenti difensivi di rete esistono. Imparerai anche a verificare dall'esterno cosa mostra il tuo sistema, con una scansione della tua stessa macchina.

## 9.1 Cos'è l'hardening

L'**hardening** (irrobustimento) è l'insieme delle azioni che rendono un sistema più difficile da attaccare. Non aggiunge prodotti: **toglie** ciò che non serve e **stringe** ciò che resta. Si basa sui principi del capitolo 1: minimo privilegio e superficie d'attacco ridotta.

Una lista di controllo di base per un sistema Linux:

- **Aggiornare** il sistema e attivare gli aggiornamenti di sicurezza automatici.
- **Disattivare i servizi inutili** e chiudere le porte che non servono.
- **Usare un account normale** e `sudo`, non lavorare come root.
- **Proteggere l'accesso remoto**: SSH con chiavi, senza accesso diretto di root.
- **Attivare il firewall** con regole minime.
- **Controllare i permessi** dei file sensibili.
- **Tenere i log** e guardarli.

## 9.2 Proteggere SSH

SSH ascolta di default sulla porta 22 ed è un bersaglio costante di tentativi automatici di accesso. Il file di configurazione del server è `/etc/ssh/sshd_config`. Le impostazioni principali sono:

- `PermitRootLogin no`: impedisce il login diretto come root;
- `PasswordAuthentication no`: consente solo l'accesso con chiave (da attivare dopo aver verificato che la chiave funzioni, altrimenti ti blocchi fuori);
- `PubkeyAuthentication yes`: abilita le chiavi;
- limitare gli utenti ammessi, quando possibile.

Cambiare la porta di SSH riduce il rumore nei log, ma **non è una vera protezione**: chi scansiona la rete la trova comunque.

## 9.3 Il firewall

Hai già visto `ufw` nel capitolo 9 del Libro 2. La logica di base è:

- **negare tutto** il traffico in entrata per impostazione predefinita;

- **consentire solo** ciò che serve, come SSH (22/tcp) o un server web (80/tcp e 443/tcp);
- ricordare di consentire SSH **prima** di attivare il firewall su una macchina remota.

## 9.4 Strumenti difensivi di rete

Oltre al firewall, nelle reti più strutturate si trovano:

- **Segmentazione**: dividere la rete in zone separate (per esempio rete degli ospiti, dispositivi smart e computer di lavoro), così un dispositivo compromesso non raggiunge tutto il resto. Molti router permettono una rete Wi-Fi ospiti.
- **IDS e IPS**: sistemi che osservano il traffico e riconoscono comportamenti sospetti. L'**IDS** (Intrusion Detection System) segnala, l'**IPS** (Intrusion Prevention System) blocca. Esempi open source sono Snort e Suricata.
- **VPN**: crea un canale cifrato tra il tuo dispositivo e un'altra rete. Protegge il traffico su reti non fidate, come un Wi-Fi pubblico. Non rende anonimi e sposta la fiducia sul fornitore della VPN.
- **Wi-Fi sicuro**: WPA2 o WPA3, password lunga, WPS disattivato, firmware del router aggiornato (capitolo 8 del Libro 1).
- **SIEM**: raccolgono e correlano i log di molti sistemi, per rilevare attacchi. Li incontrerai quando parleremo di difesa e monitoraggio.

## 9.5 Scansione e consenso

Per capire cosa mostra un sistema all'esterno si usa un **port scanner**, il più noto è **nmap**. Fa lo stesso lavoro che facevi a mano con `ss`, ma dall'esterno: prova le porte e riporta quali risultano aperte e che servizio sembra ascoltare.

**Regola fondamentale: scansiona solo sistemi tuoi o per i quali hai un'autorizzazione scritta.** In molte legislazioni, Italia compresa, accedere o tentare di accedere senza permesso a sistemi altrui può costituire reato, e anche una semplice scansione può essere considerata ostile e venire segnalata. In questo capitolo scansionerai solo la tua stessa macchina, con l'indirizzo `localhost`.

## 9.6 Esercizio pratico

Installa il server SSH e osserva le impostazioni attive:

```
 sudo apt install openssh-server
 sudo systemctl status ssh
 sudo sshd -T | grep -Ei \
   "permitrootlogin|passwordauthentication|pubkeyauthentication"
```

Se `sshd -T` segnala un errore sulla directory `/run/sshd`, avvia prima il servizio con `sudo` `systemctl start ssh`. Se `systemctl` non funziona, rivedi il capitolo 7 del Libro 2 per attivare systemd.

Controlla firewall e permessi:

```
 sudo ufw status
 find / -perm -4000 -type f 2>/dev/null
```

Il secondo comando elenca i programmi con il permesso SUID, visti nel capitolo 6 del Libro 2. Annota quanti ne trovi e riconosci `passwd` e `sudo`.

Ora la scansione della tua macchina:

```
 sudo apt install nmap
 nmap localhost
 sudo systemctl stop ssh
 nmap localhost
 sudo systemctl start ssh
 nmap -sV localhost
```

Confronta i risultati: con SSH attivo compare la porta 22, con SSH fermo scompare. Hai visto con i tuoi occhi come ogni servizio attivo aumenta la superficie d'attacco. Il parametro `-sV` prova a riconoscere nome e versione del servizio.

Alla fine ferma e disattiva il server SSH, che per ora non ti serve:

```
 sudo systemctl disable --now ssh
```

## Verifica del capitolo

1. Cos'è l'hardening e qual è il suo principio guida?
2. Quali sono due impostazioni di SSH che migliorano la sicurezza?
3. Qual è la differenza tra IDS e IPS?
4. Perché la segmentazione della rete limita i danni di un dispositivo compromesso?
5. Perché bisogna avere sempre un'autorizzazione prima di scansionare una rete?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 10.

# Capitolo 10: Backup, incidenti, etica e come

**continuare**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come proteggere i dati con i backup, quali sono le fasi della risposta a un incidente, quali sono i principali riferimenti normativi ed etici, e quali strade professionali e di studio hai davanti. Chiude il Libro 3 e prepara il Libro 4.

## 10.1 Il backup: l'ultima difesa

Nessuna difesa è perfetta. Quando tutto il resto fallisce (un ransomware, un guasto del disco, un errore umano) il **backup** è ciò che ti permette di ripartire. Un backup serve alla **disponibilità** e all'**integrità** dei dati.

La regola più nota è **3-2-1**:

- **3** copie dei dati (l'originale più due backup);
- su **2** supporti diversi (per esempio disco esterno e cloud);
- con **1** copia fuori sede, o comunque scollegata dal computer.

Due avvertenze importanti. Un ransomware cifra anche i backup raggiungibili dal computer: serve almeno una copia **offline o non modificabile**. E un backup mai provato non è un backup: devi controllare ogni tanto che il **ripristino funzioni davvero**.

## 10.2 La risposta a un incidente

Un **incidente di sicurezza** è un evento che mette a rischio riservatezza, integrità o disponibilità. Quando succede, un metodo ordinato evita decisioni prese nel panico. Le fasi, secondo lo schema del NIST, sono:

1. **Preparazione**: avere backup, log, contatti e un piano prima che serva.
2. **Rilevamento e analisi**: accorgersi dell'evento e capire cosa è successo, quali sistemi sono coinvolti.
3. **Contenimento, eliminazione e ripristino**: isolare i sistemi compromessi (per esempio scollegandoli dalla rete), rimuovere la causa, ripristinare dal backup.
4. **Attività successive**: capire cosa è andato storto e migliorare. Senza questo passo gli incidenti si ripetono.

Alcune regole pratiche: non cancellare i log, non spegnere in modo frettoloso se serve capire cosa è successo, annota ora e azioni. In ambito aziendale esiste anche l'obbligo di avvisare le persone responsabili.

## 10.3 Leggi e normative: un orientamento

La sicurezza informatica ha anche una dimensione legale. Questo è un orientamento generale, non una consulenza legale.

- **Reati informatici**: in Italia sono previsti dal Codice penale, per esempio l'accesso abusivo a un sistema informatico. Tentare di entrare in sistemi altrui senza autorizzazione è reato, anche se "per curiosità" o "per dimostrare una vulnerabilità".
- **GDPR**: il regolamento europeo sulla protezione dei dati personali. Prevede, tra l'altro, che una violazione di dati personali vada notificata all'autorità di controllo, in generale entro 72 ore da quando se ne ha conoscenza.
- **NIS2**: la direttiva europea che alza i requisiti di sicurezza per molte organizzazioni, recepita in Italia nel 2024.
- **Standard e riferimenti**: **ISO/IEC 27001** (sistemi di gestione della sicurezza), **NIST Cybersecurity Framework**, **CIS Controls** e, per le applicazioni web, la **OWASP Top 10**.

## 10.4 L'etica del professionista

La differenza tra un professionista e un criminale è l'**autorizzazione** e l'**intento**. Alcuni principi:

- agisci solo su sistemi tuoi o per cui hai un **permesso scritto** che definisce cosa puoi fare (il cosiddetto ambito, o *scope*);
- tratta con riservatezza i dati che incontri;
- se scopri una vulnerabilità, usa la **divulgazione responsabile**: avvisa il responsabile e dagli il tempo di correggere, senza sfruttarla e senza pubblicarla subito;
- non fare danni: un test non deve interrompere i servizi.

Molte aziende pubblicano programmi di **bug bounty**, che autorizzano la ricerca di vulnerabilità secondo regole precise e pagano chi le segnala. I laboratori didattici (TryHackMe, Hack The Box, OverTheWire) sono ambienti creati apposta per esercitarsi in modo lecito.

## 10.5 Le carriere

Le strade principali in cybersecurity sono:

- **Analista SOC** (Security Operations Center): monitora gli avvisi e indaga sugli incidenti. È una porta d'ingresso comune.
- **Penetration tester**: simula attacchi autorizzati per trovare le vulnerabilità.
- **Incident responder** e **analista di digital forensics**: gestiscono e ricostruiscono gli incidenti.
- **Security engineer**: costruisce e configura le difese.
- **GRC** (Governance, Risk e Compliance): rischio, normative e audit. Meno tecnico, molto richiesto.

- **Sicurezza del cloud e delle applicazioni**: specializzazioni in forte crescita.

Per le certificazioni di partenza si citano spesso **CompTIA Security+**, il **Google Cybersecurity Certificate** e **ISC2 Certified in Cybersecurity**. Condizioni, costi e offerte gratuite cambiano nel tempo, quindi controlla i siti ufficiali prima di decidere.

Ricorda anche che nessuno si forma solo con i libri: un portfolio fatto di laboratori risolti, appunti pubblicati e piccoli progetti su GitHub pesa più di una lista di corsi.

## 10.6 Esercizio pratico

Prova un backup e un ripristino reale nella tua cartella di laboratorio:

```
 tar -czf ~/backup_lab.tar.gz ~/laboratorio
 tar -tzf ~/backup_lab.tar.gz | head
 mkdir -p /tmp/ripristino
 tar -xzf ~/backup_lab.tar.gz -C /tmp/ripristino
 ls -R /tmp/ripristino | head
 sha256sum ~/backup_lab.tar.gz
```

L'ultimo comando calcola l'hash del backup: annotalo, ti permette di verificarne l'integrità in futuro (capitolo 6). Poi rispondi per iscritto:

1. Quale delle tre copie della regola 3-2-1 hai già e quali mancano per i tuoi dati più importanti?
2. Se domani il tuo computer venisse cifrato da un ransomware, cosa perderesti? Quanto tempo ti servirebbe a ripartire?

Infine scrivi un piano personale di 30 giorni. Scegli tre azioni di sicurezza da fare (per esempio: MFA sugli account principali, password manager, aggiornamento del router, backup 3-2-1) e un laboratorio gratuito da provare, come OverTheWire (Bandit) o una stanza introduttiva di TryHackMe.

## Verifica del capitolo

1. Cosa significa la regola 3-2-1?
2. Perché un backup va provato e non solo creato?
3. Quali sono le quattro fasi della risposta a un incidente?
4. Cosa distingue un professionista della sicurezza da un attaccante?
5. Cos'è la divulgazione responsabile?

## Conclusione del Libro 3

Con questo capitolo hai completato i fondamenti: i principi della sicurezza, il rischio, le minacce e il malware, l'ingegneria sociale, le password, la crittografia, HTTPS, le vulnerabilità e l'hardening, fino a backup, incidenti ed etica. Hai ora il linguaggio e i riflessi di base per leggere un problema di sicurezza.

Il passo successivo è il Libro 4, **Analisi del traffico e reti avanzate**: tornerai su Wireshark e sui protocolli del Libro 1, ma con lo sguardo di chi cerca anomalie e attacchi nel traffico.
