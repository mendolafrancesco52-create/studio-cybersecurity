# Capitolo 1: Perché serve la crittografia

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare cosa protegge la crittografia, quali sono i suoi strumenti di base e il principio che regge tutto il resto: la sicurezza sta nella chiave, non nel segreto dell'algoritmo.

## 1.1 Che cos'è

La **crittografia** è la scienza che trasforma le informazioni in modo che solo chi ha il permesso possa leggerle, verificarle o riconoscerne l'origine. Ti serve ogni giorno: il lucchetto del browser, WhatsApp, il bancomat, le password salvate, gli aggiornamenti del telefono.

## 1.2 Cosa protegge

Ricordi la triade del Libro 3: riservatezza, integrità, disponibilità. La crittografia ne protegge soprattutto due, e ne aggiunge altre:

- **riservatezza**: solo chi autorizzato legge (cifratura);
- **integrità**: si scopre se un dato è stato modificato (hash, codici di autenticazione);
- **autenticità**: si sa chi ha prodotto un dato (firme digitali, certificati);
- **non ripudio**: l'autore non può negare di aver firmato.

Non protegge la **disponibilità**, e non risolve i problemi dell'utente (una password debole, un computer infetto).

## 1.3 I quattro strumenti

1. **Hash**: impronta di un dato (capitolo 2).
2. **Cifratura simmetrica**: una sola chiave per cifrare e decifrare (capitolo 3).
3. **Cifratura asimmetrica**: coppia di chiavi, pubblica e privata (capitolo 4).
4. **Firme e codici di autenticazione**: integrità e origine (capitolo 5).

Dalla loro combinazione nascono certificati, TLS, VPN, cifratura dei dischi e messaggistica sicura.

## 1.4 Il principio di Kerckhoffs

Un sistema crittografico deve restare sicuro **anche se il nemico conosce tutto tranne la chiave**. In pratica: usa algoritmi **pubblici, studiati e standardizzati**, e proteggi le chiavi. Un algoritmo segreto "fatto in casa" è quasi sempre debole, perché nessuno lo ha messo alla prova. Per questo la regola d'oro è: **non inventare la tua crittografia**.

Analogia: il meccanismo di un buon lucchetto è noto a tutti. Ciò che lo rende sicuro è che la chiave sia tua e non si indovini.

## 1.5 Un po' di storia in due righe

Il cifrario di Cesare spostava le lettere di un numero fisso: si rompe in pochi minuti. La crittografia moderna si basa invece su problemi matematici che i calcolatori non sanno risolvere in tempi ragionevoli. Quando un calcolatore diventa più potente, si usano chiavi più lunghe o algoritmi nuovi.

## 1.6 Esercizio pratico

Esercizio con carta e penna, poi un controllo al computer.

1. Cifra la parola `SICUREZZA` con un cifrario di Cesare di spostamento 3 (la A diventa D, e così via). Annota il risultato.
2. Spiega in due righe perché un attaccante lo romperebbe provando solo 25 possibilità.
3. Verifica la versione di OpenSSL nella tua VM Ubuntu: `openssl version`.

Scrivi nel quaderno: quale dei quattro strumenti useresti per (a) nascondere un documento, (b) accorgerti che un file è stato modificato, (c) dimostrare che un messaggio viene da te.

## Verifica del capitolo

1. Quali proprietà protegge la crittografia?
2. Cosa non protegge?
3. Quali sono i quattro strumenti di base?
4. Cosa dice il principio di Kerckhoffs?
5. Perché non si deve inventare la propria crittografia?

# Capitolo 2: Hash

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è una funzione di hash, a cosa serve e perché MD5 e SHA-1 non vanno più usati per la sicurezza.

## 2.1 L'impronta digitale dei dati

Una **funzione di hash** prende un dato di qualsiasi lunghezza e produce una stringa di lunghezza fissa, l'**impronta** (*digest*). Proprietà:

- **deterministica**: lo stesso dato dà sempre la stessa impronta;
- **a senso unico**: dall'impronta non si ricostruisce il dato;
- **effetto valanga**: cambiare un solo carattere cambia tutta l'impronta;
- **resistente alle collisioni**: è impraticabile trovare due dati diversi con la stessa impronta.

Analogia: l'impronta digitale di una persona. Identifica, ma non permette di ricostruire la persona.

## 2.2 Gli algoritmi

- **SHA-256** e **SHA-512** (famiglia SHA-2): standard di uso comune.
- **SHA-3** e **BLAKE2**: alternative moderne.
- **MD5** e **SHA-1**: **obsoleti per la sicurezza** (sono state dimostrate collisioni). Si usano ancora per verifiche non critiche, ma non per firme o certificati.

## 2.3 A cosa serve

- **verificare l'integrità** di un file scaricato, confrontando l'hash pubblicato con quello calcolato;
- **identificare** file (Libro 8) e commit (Git);
- come base di **firme digitali** e **codici di autenticazione**;
- **conservare password**, ma solo con funzioni lente e con salt (capitolo 8), non con un hash semplice.

## 2.4 Esercizio pratico

Nella VM Ubuntu, nella cartella `~/laboratorio`:

```
 echo -n "ciao" | sha256sum
 echo -n "Ciao" | sha256sum
```

Confronta i due risultati: una sola lettera maiuscola cambia tutto (effetto valanga). L'opzione `-n` evita l'a capo finale: prova senza e osserva la differenza.

Poi calcola l'hash di un file e verificane l'integrità:

```
 echo "documento importante" > doc.txt
 sha256sum doc.txt > doc.txt.sha256
 sha256sum -c doc.txt.sha256
 echo "modificato" >> doc.txt
 sha256sum -c doc.txt.sha256
```

Il primo controllo deve dire `OK`, il secondo `FALLITO`. Infine, in Python:

```
 python3 -c "import hashlib; \
 print(hashlib.sha256(b'ciao').hexdigest())"
```

Il risultato deve coincidere con il primo del terminale. Rispondi: perché si pubblica l'hash di un file di installazione accanto al file? E perché questo non basta, se l'attaccante controlla anche la pagina dove è pubblicato l'hash? (Suggerimento: capitolo 5.)

## Verifica del capitolo

1. Quali proprietà ha una funzione di hash?
2. Cos'è l'effetto valanga?
3. Perché MD5 e SHA-1 non vanno usati per la sicurezza?
4. Come si verifica l'integrità di un file scaricato?
5. Perché un hash semplice non basta per conservare le password?

# Capitolo 3: Cifratura simmetrica

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come funziona la cifratura con chiave unica, cosa sono AES, modalità, nonce e perché la gestione delle chiavi è il vero problema.

## 3.1 Una chiave sola

Nella **cifratura simmetrica** la stessa chiave serve a cifrare e a decifrare. Analogia: un lucchetto con un solo mazzo di chiavi uguali: chi ha la chiave apre. È **veloce**, quindi si usa per cifrare grandi quantità di dati (dischi, file, traffico).

Il problema: **come far arrivare la chiave** a chi deve leggere, senza che qualcuno la intercetti? Lo risolve la cifratura asimmetrica (capitolo 4).

## 3.2 AES

**AES** (*Advanced Encryption Standard*) è lo standard in uso, con chiavi da 128, 192 o 256 bit. È considerato sicuro se usato correttamente. Altri algoritmi moderni: **ChaCha20**, molto usato su dispositivi mobili. Algoritmi come **DES** e **RC4** sono obsoleti.

## 3.3 Le modalità e gli errori tipici

AES cifra blocchi di 16 byte. Per cifrare messaggi più lunghi serve una **modalità di funzionamento**:

- **ECB**: cifra ogni blocco allo stesso modo, quindi blocchi uguali producono output uguali e **rivelano schemi**. **Non usarla mai**.
- **CBC** e **CTR**: usano un valore iniziale casuale; richiedono attenzione e **non garantiscono l'integrità**.
- **GCM** (e **ChaCha20-Poly1305**): sono modalità **autenticate (AEAD)**: cifrano e verificano che nulla sia stato alterato. È la scelta consigliata oggi.

Due errori frequenti:

- **riutilizzare lo stesso nonce** (un numero usato una volta) con la stessa chiave: in alcune modalità è catastrofico;
- **cifrare senza autenticare**: un attaccante può modificare il testo cifrato senza che nessuno se ne accorga.

Per questo si usano **librerie e protocolli collaudati**, non codice scritto a mano.

## 3.4 Dalla password alla chiave

Spesso la chiave deriva da una **password**. Una password non è una chiave: per trasformarla serve una funzione di **derivazione** lenta e con salt, come PBKDF2, scrypt o Argon2 (capitolo 8). Il comando `openssl enc -pbkdf2` usato qui fa proprio questo.

## 3.5 Esercizio pratico

Nella VM Ubuntu, nella cartella `~/laboratorio`:

```
 echo "messaggio segreto" > msg.txt
 openssl enc -aes-256-cbc -pbkdf2 -salt -in msg.txt \
   -out msg.enc -pass pass:frase-di-prova
 cat msg.enc | head -c 60 | xxd | head -3
 openssl enc -d -aes-256-cbc -pbkdf2 -in msg.enc \
   -pass pass:frase-di-prova
```

La prima riga cifra, la terza stampa il file cifrato come byte illeggibili, la quarta decifra e deve mostrare il testo originale. Poi:

1. cifra **di nuovo** lo stesso file in `msg2.enc` e confronta con `cmp msg.enc msg2.enc`: i file sono diversi? Perché? (Suggerimento: salt casuale.)
2. prova a decifrare con una frase **sbagliata** e annota l'errore;
3. spiega perché `-pass pass:...` sulla riga di comando non va usato per password vere (la riga può restare nella cronologia dei comandi e nell'elenco dei processi).

Per usi reali, `openssl enc` è adatto solo agli esperimenti: per i file importanti si usano strumenti dedicati e consolidati (capitolo 9).

## Verifica del capitolo

1. Qual è il punto di forza e quale il problema della cifratura simmetrica?
2. Perché ECB non va mai usata?
3. Cosa significa che una modalità è autenticata?
4. Perché non si riutilizza un nonce?
5. Perché una password non si usa direttamente come chiave?

# Capitolo 4: Cifratura asimmetrica e scambio

**di chiavi**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come funzionano coppie di chiavi pubblica e privata, a cosa servono RSA e le curve ellittiche e come due sconosciuti concordano una chiave su un canale non protetto.

## 4.1 Due chiavi

Nella **cifratura asimmetrica** ogni persona ha una **coppia di chiavi** legate matematicamente:

- la **chiave pubblica**, che si può dare a tutti;
- la **chiave privata**, che resta segreta.

Ciò che si cifra con la pubblica si decifra **solo** con la privata. Analogia: una cassetta delle lettere. Chiunque può imbucare (chiave pubblica), ma solo il proprietario ha la chiave per aprirla (privata).

## 4.2 Gli algoritmi

- **RSA**: basato sulla difficoltà di scomporre numeri molto grandi; si usano chiavi da almeno 2048 bit (oggi spesso 3072).
- **Curve ellittiche (ECC)**: stessa sicurezza con chiavi molto più piccole e veloci; esempi: **ECDSA**, **Ed25519**, **X25519**.

La cifratura asimmetrica è **lenta** e adatta a pochi dati, quindi si usa per **scambiare chiavi** e per **firmare**, mentre i dati veri si cifrano con la simmetrica.

## 4.3 Lo scambio di chiavi

Il problema del capitolo 3: come concordare una chiave simmetrica? Con lo **scambio di chiavi Diffie-Hellman** (e la versione con curve ellittiche, ECDH), due parti, parlando in pubblico, arrivano alla **stessa chiave segreta** senza mai inviarla. L'idea con i colori: ciascuno mescola un colore segreto con un colore pubblico comune e si scambiano le miscele; poi ognuno aggiunge il proprio colore segreto e ottengono lo stesso colore finale. Chi ascolta vede solo le miscele, e da quelle non riesce a ricavare il colore finale.

Nelle versioni **effimere** (DHE/ECDHE) la chiave cambia a ogni sessione: se una chiave viene rubata in futuro, le comunicazioni passate restano protette (**forward secrecy**).

## 4.4 Le chiavi: protezione

La chiave privata è il bene più prezioso. Va conservata con permessi stretti (Libro 2: `chmod` `600`), protetta da una frase d'accesso, mai condivisa e mai inserita in un repository. Se viene compromessa, va **revocata e sostituita**.

## 4.5 Esercizio pratico

Nella VM Ubuntu, nella cartella `~/laboratorio`:

```
 openssl genpkey -algorithm RSA \
   -pkeyopt rsa_keygen_bits:2048 -out priv.pem
 openssl pkey -in priv.pem -pubout -out pub.pem
 chmod 600 priv.pem
 cat pub.pem
```

La chiave privata si crea con la prima riga (compare un'animazione di puntini, è normale); la seconda ricava la pubblica; la terza ne protegge i permessi. Poi cifra e decifra un piccolo messaggio:

```
 openssl pkeyutl -encrypt -pubin -inkey pub.pem \
   -in msg.txt -out rsa.enc
 openssl pkeyutl -decrypt -inkey priv.pem -in rsa.enc
```

Annota: cosa mostra `cat pub.pem` e perché puoi condividerlo? Cosa succederebbe se qualcuno ottenesse `priv.pem`? Perché la cifratura RSA diretta non si usa per file grandi?

## Verifica del capitolo

1. Cosa sono chiave pubblica e privata e a cosa serve ciascuna?
2. Perché la cifratura asimmetrica non si usa per grandi quantità di dati?
3. Cosa permette lo scambio Diffie-Hellman?
4. Cos'è la forward secrecy?
5. Come si protegge una chiave privata?

# Capitolo 5: Firme digitali e codici di

**autenticazione**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come si dimostra l'origine e l'integrità di un dato con una firma digitale o con un HMAC, e la differenza tra i due.

## 5.1 La firma digitale

Una **firma digitale** dimostra **chi** ha prodotto un dato e che **non è stato modificato**. Funziona al contrario della cifratura: si **firma con la chiave privata** e chiunque **verifica con la chiave pubblica**.

In pratica si calcola l'hash del messaggio e si firma l'hash. Se cambia anche un solo carattere, la verifica fallisce.

Analogia: un sigillo di ceralacca che solo tu puoi imprimere, ma che chiunque può riconoscere come tuo.

## 5.2 HMAC

Un **HMAC** è un codice calcolato con un hash e una **chiave segreta condivisa**. Dimostra integrità e autenticità tra due parti che condividono la chiave, ma, a differenza della firma, **non prova chi dei due l'ha prodotto**, perché entrambi possono generarlo. È veloce e molto usato (per esempio per autenticare le richieste delle API e nei cookie firmati).

## 5.3 Firma o HMAC?

- **Firma**: molti possono verificare, uno solo firma; serve un'infrastruttura di chiavi pubbliche; offre non ripudio.
- **HMAC**: due parti con un segreto condiviso; semplice e veloce.

## 5.4 Dove si usano

Aggiornamenti di software e firmware, firma del codice, firma dei documenti (anche con valore legale, con la firma digitale qualificata), posta firmata, certificati (capitolo 6), commit firmati in Git, token JWT (Libro 5).

## 5.5 Esercizio pratico

Nella VM Ubuntu, con le chiavi del capitolo 4:

```
 openssl dgst -sha256 -sign priv.pem -out firma.bin msg.txt
 openssl dgst -sha256 -verify pub.pem -signature firma.bin msg.txt
 echo "messaggio alterato" > msg_alt.txt
 openssl dgst -sha256 -verify pub.pem -signature firma.bin msg_alt.txt
```

La prima firma, la seconda verifica e deve dire `Verified OK`, la quarta con il file modificato deve dire `Verification failure`. Poi l'HMAC:

```
 echo -n "dati" | openssl dgst -sha256 -hmac "chiave-di-prova"
 echo -n "dati" | openssl dgst -sha256 -hmac "altra-chiave"
 echo -n "dati!" | openssl dgst -sha256 -hmac "chiave-di-prova"
```

Annota: cosa cambia cambiando la chiave? E cambiando un carattere dei dati? Rispondi poi alla domanda lasciata aperta nel capitolo 2: perché pubblicare solo l'hash accanto a un file non basta se l'attaccante controlla la pagina, e come lo risolverebbe una firma?

## Verifica del capitolo

1. Con quale chiave si firma e con quale si verifica?
2. Cosa succede alla firma se il messaggio viene alterato?
3. Qual è la differenza tra firma digitale e HMAC?
4. Perché un HMAC non offre non ripudio?
5. Dove si usano le firme digitali nella vita quotidiana?

# Capitolo 6: Certificati e PKI

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è un certificato digitale, come la catena di fiducia permette di sapere di chi è una chiave pubblica e cosa succede quando un certificato è scaduto o revocato.

## 6.1 Il problema della fiducia

Con la cifratura asimmetrica, come sai che la chiave pubblica che hai ricevuto è davvero della tua banca e non di un impostore? Serve qualcuno di fidato che lo garantisca.

## 6.2 Il certificato

Un **certificato digitale** (standard X.509) collega una **chiave pubblica** a un'**identità** (per esempio un dominio) ed è **firmato da un'autorità** di certificazione. Contiene, tra l'altro: il soggetto, la chiave pubblica, l'emittente, le date di validità, i nomi di dominio ammessi (SAN) e la firma dell'emittente.

## 6.3 La catena di fiducia

Le **autorità di certificazione** (CA) sono organizzazioni di cui il sistema operativo e il browser si fidano a priori: i loro certificati radice sono preinstallati nell'**archivio di fiducia**. Una CA radice firma certificati **intermedi**, che a loro volta firmano i certificati dei siti. Il browser verifica l'intera **catena** fino a una radice di cui si fida.

L'insieme di CA, regole, processi e software si chiama **PKI** (*Public Key Infrastructure*).

## 6.4 Cosa controlla il browser

- la catena porta a una CA fidata;
- il certificato non è **scaduto**;
- il nome del sito è tra quelli del certificato;
- il certificato non è stato **revocato** (con meccanismi come OCSP o liste di revoca);
- i registri pubblici **Certificate Transparency** contengono il certificato, e permettono ai proprietari dei domini di scoprire certificati emessi a loro insaputa.

## 6.5 Let's Encrypt e certificati autofirmati

**Let's Encrypt** è una CA gratuita e automatica, che ha reso HTTPS accessibile a tutti. Un certificato **autofirmato** è firmato dalla propria stessa chiave: nessuno si fida automaticamente, ma va benissimo per laboratori e test.

Un errore classico degli utenti è **ignorare l'avviso** del browser: l'avviso dice che qualcosa nella catena di fiducia non torna, ed è il segnale da non scavalcare per abitudine.

## 6.6 Esercizio pratico

**Parte 1: un certificato autofirmato per il laboratorio.**

```
 openssl req -x509 -newkey rsa:2048 -nodes -keyout k.pem \
   -out c.pem -days 30 -subj "/CN=localhost"
 openssl x509 -in c.pem -noout -subject -issuer -dates
```

Annota il soggetto, l'emittente (uguale, perché autofirmato) e le date di validità.

**Parte 2: guardare un certificato vero.** Nel browser, apri un sito HTTPS che conosci, clicca sul lucchetto e apri i dettagli del certificato. Annota: chi l'ha emesso, quando scade, quali nomi copre e la catena fino alla radice.

**Parte 3: da terminale** (se la rete della VM lo consente):

```
 openssl s_client -connect example.com:443 \
   -servername example.com </dev/null 2>/dev/null \
   | openssl x509 -noout -issuer -dates
```

Questa lettura è equivalente a visitare il sito. Annota l'emittente e la data di scadenza.

## Verifica del capitolo

1. Cosa contiene un certificato X.509?
2. Cos'è una catena di fiducia?
3. Cosa verifica il browser prima di mostrare il lucchetto?
4. Cos'è Certificate Transparency?
5. Perché non si ignorano gli avvisi sui certificati?

# Capitolo 7: TLS in pratica

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come si svolge una connessione TLS, che cosa protegge, cosa non protegge e come si verifica la configurazione di un server.

## 7.1 Il protocollo dietro HTTPS

**TLS** (*Transport Layer Security*) è il protocollo che protegge HTTPS, la posta, molte API e le VPN basate su TLS. Mette insieme tutto ciò che hai visto:

1. **ClientHello**: il client propone versioni e suite di cifratura.
2. **ServerHello e certificato**: il server sceglie e presenta il certificato.
3. **Scambio di chiavi** (ECDHE): client e server concordano una chiave segreta di sessione.
4. **Verifica** del certificato e conferma che entrambi hanno la stessa chiave.
5. **Dati cifrati** con cifratura simmetrica autenticata (AES-GCM o ChaCha20-Poly1305).

Nel Libro 4 hai visto le prime fasi nel traffico con Wireshark: le informazioni iniziali sono visibili, i dati dopo no.

## 7.2 Versioni e suite

- **TLS 1.3** (2018): più veloce e più sicuro, con meno opzioni; rimuove algoritmi deboli.
- **TLS 1.2**: ancora diffuso, sicuro se ben configurato.
- **SSL, TLS 1.0 e 1.1**: obsoleti e da disattivare.

Una **suite di cifratura** indica quali algoritmi si usano per scambio chiavi, autenticazione, cifratura e integrità.

## 7.3 Cosa protegge e cosa no

Protegge **dati in transito** da lettura e modifica da parte di chi sta in mezzo. **Non protegge**:

- i dati una volta arrivati sul server o sul dispositivo;
- da un sito malevolo con un certificato valido (il lucchetto dice che la connessione è cifrata verso **quel sito**, non che il sito sia onesto);
- i **metadati**: indirizzi, dimensioni, tempi e, in genere, il nome del sito richiesto.

## 7.4 HSTS e altre migliorie

L'intestazione **HSTS** (Libro 5, capitolo 8) obbliga il browser a usare sempre HTTPS. Altre pratiche: reindirizzare da HTTP, rinnovare automaticamente i certificati, disattivare le versioni obsolete, usare suite moderne.

## 7.5 Verificare un server

Esistono servizi gratuiti che valutano la configurazione TLS di un sito pubblico (per esempio i test di Qualys SSL Labs) e strumenti come `openssl s_client`. **Valuta solo siti tuoi o siti pubblici in modo non invasivo**, seguendo le condizioni d'uso del servizio.

## 7.6 Esercizio pratico

**Parte 1: osservare una connessione.** Da terminale, se la rete lo consente:

```
 openssl s_client -connect example.com:443 \
   -servername example.com </dev/null 2>/dev/null \
   | grep -E "Protocol|Cipher"
```

Annota la versione di TLS negoziata e la suite di cifratura. Ripeti con un secondo sito pubblico e confronta.

**Parte 2: in Wireshark.** Se hai Wireshark (Libro 4), avvia una cattura, visita un sito HTTPS e filtra con `tls.handshake`. Cerca ClientHello e ServerHello: cosa vedi in chiaro? Cosa non riesci a leggere?

**Parte 3: riflessione.** Scrivi nel quaderno tre cose che HTTPS **non** ti protegge e un esempio di sito malevolo che comunque mostra il lucchetto.

## Verifica del capitolo

1. Quali sono le fasi principali di una connessione TLS?
2. Quali versioni di TLS sono obsolete?
3. Cosa significa che il lucchetto non garantisce l'onestà di un sito?
4. Quali informazioni restano visibili anche con TLS?
5. Come si controlla la configurazione TLS di un sito proprio?

# Capitolo 8: Password, chiavi e segreti

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come si conservano le password in modo sicuro, cos'è una funzione di derivazione di chiavi, come si generano valori casuali e come si gestiscono i segreti.

## 8.1 Conservare le password

Un'applicazione non memorizza la password, ma il suo **hash**. Un hash veloce come SHA-256 è però **inadatto**: un attaccante che ruba il database può provare miliardi di combinazioni al secondo. Servono funzioni **volutamente lente e costose**:

- **Argon2** (consigliata), **scrypt**, **bcrypt**, **PBKDF2**.

Con un **salt** (valore casuale diverso per ogni utente), due utenti con la stessa password hanno hash diversi e gli elenchi pre-calcolati (*rainbow table*) diventano inutili. Un **pepper** è un segreto aggiuntivo, tenuto fuori dal database.

## 8.2 Le password dei tuoi account

- una password **unica** per ogni servizio;
- **lunga**: una frase di 4-5 parole casuali è più forte e più facile da ricordare di una breve piena di simboli;
- un **gestore di password** per ricordarle;
- **MFA**, meglio con chiavi di sicurezza (FIDO2/passkey), che sono resistenti al phishing;
- controlla se compari in violazioni note.

## 8.3 Numeri casuali

La sicurezza dipende dalla **casualità**: chiavi, nonce, salt e token devono essere imprevedibili. In Python, il modulo `random` **non** è adatto alla sicurezza (è prevedibile); si usa `secrets` (o `os.urandom`). In molte librerie la funzione giusta ha "secure" o "crypto" nel nome.

## 8.4 Gestire i segreti

Come nel Libro 5, capitolo 8: non nel codice, non nei repository, variabili d'ambiente o gestori di segreti, **rotazione** periodica e dopo ogni sospetto, permessi minimi, e **cifratura** dei backup.

## 8.5 Esercizio pratico

Nella VM Ubuntu:

```
 python3 -c "import secrets; print(secrets.token_hex(16))"
 python3 -c "import secrets; print(secrets.token_urlsafe(16))"
```

Rieseguili: ogni volta il valore è diverso. Poi crea `kdf_demo.py` per vedere una derivazione lenta con salt:

```
 import hashlib
 import os
 import time
```

```
 password = b"la-mia-passphrase-di-prova"
 salt = os.urandom(16)
```

```
 t = time.time()
 h1 = hashlib.sha256(salt + password).hexdigest()
 print("SHA-256 semplice:", round(time.time() - t, 6), "s")
```

```
 t = time.time()
 h2 = hashlib.scrypt(password, salt=salt, n=2**15, r=8, p=1,
                     maxmem=64 * 1024 * 1024)
 print("scrypt:", round(time.time() - t, 6), "s")
 print(h1[:20], h2.hex()[:20])
```

Esegui `python3 kdf_demo.py` e confronta i tempi: lo scrypt è molto più lento. Annota perché per le password la lentezza è una **qualità**. Infine genera con `diceware` o a mano una frase di quattro parole scelte a caso da un libro (non pensate da te) e annota perché è più sicura di una parola con un numero.

## Verifica del capitolo

1. Perché SHA-256 semplice è inadatto per le password?
2. A cosa serve il salt?
3. Quale funzione si usa in Python per valori sicuri?
4. Cosa rende forte una passphrase?
5. Perché le chiavi di sicurezza FIDO2 resistono al phishing?

# Capitolo 9: Crittografia nella vita reale

## Obiettivo del capitolo

Alla fine di questo capitolo saprai quali strumenti consolidati usare (cifratura di dischi, VPN, messaggistica, posta) e quali errori comuni evitare.

## 9.1 Strumenti consolidati

- **Cifratura del disco**: **BitLocker** (Windows) e **LUKS** (Linux), o **FileVault** (macOS). Se perdi il portatile, i dati restano illeggibili. Conserva con cura la chiave di ripristino.
- **Cifratura dei file e degli archivi**: strumenti come **age**, **GnuPG** o i volumi di **VeraCrypt**.
- **VPN**: **WireGuard** e **OpenVPN** creano un tunnel cifrato verso un altro punto della rete. Proteggono dal traffico intercettato in una rete non fidata, ma spostano la fiducia sul gestore della VPN.
- **Messaggistica con cifratura end-to-end** (come Signal): solo mittente e destinatario leggono i messaggi, non il servizio.
- **SSH**: accesso remoto cifrato con coppie di chiavi (Libro 2).
- **Gestori di password**: conservano i segreti cifrati con una chiave derivata dalla password principale.

## 9.2 Gli errori comuni

- **inventare** algoritmi o protocolli;
- usare algoritmi **obsoleti** (MD5, SHA-1, DES, RC4, ECB) per la sicurezza;
- **hard-coding** di chiavi nel codice;
- **chiavi deboli o prevedibili** (casualità sbagliata);
- **cifrare senza autenticare**;
- **disattivare la verifica dei certificati** "per far funzionare" un test: è come togliere la serratura;
- **perdere le chiavi** o non avere un piano di recupero;
- credere che **cifrare risolva tutto**: i dati vanno protetti anche negli altri punti (Libro 3).

## 9.3 Crittografia e computer quantistici

Un computer quantistico sufficientemente potente potrebbe rompere RSA e le curve ellittiche. Per questo si sta standardizzando la **crittografia post-quantistica** (per esempio gli algoritmi ML-KEM e ML-DSA del NIST), e alcune implementazioni usano già soluzioni ibride. Per chi inizia, il consiglio pratico è: **usa le librerie e i protocolli aggiornati**, e sappi che il settore si sta preparando alla transizione.

## 9.4 Un occhio alla legge

In molti paesi la crittografia è legale e incoraggiata per la protezione dei dati (il GDPR la cita tra le misure appropriate). Alcune giurisdizioni hanno restrizioni sull'esportazione o sull'uso: informati se lavori a livello internazionale.

## 9.5 Esercizio pratico

**Parte 1: controlla i tuoi dispositivi.** Su Windows, in *Impostazioni*, *Privacy e sicurezza*, verifica se è attiva la **cifratura del dispositivo** o BitLocker (alcune edizioni di Windows la offrono con limitazioni). Annota lo stato e dove si trova la tua chiave di ripristino. Su telefono: controlla che il blocco schermo sia attivo e la cifratura abilitata (nei dispositivi moderni lo è di default).

**Parte 2: SSH con chiavi.** Nella VM Ubuntu:

```
 ssh-keygen -t ed25519 -f ~/laboratorio/chiave_prova
 cat ~/laboratorio/chiave_prova.pub
 ls -l ~/laboratorio/chiave_prova
```

Quando richiesto, inserisci una frase d'accesso. Annota: quale file è pubblico e quale privato, i loro permessi e dove metteresti la pubblica per accedere a un server (nel file `authorized_keys` del server). **Non usare questa chiave di prova per server reali.**

**Parte 3: errori.** Scrivi un elenco di tre scelte sbagliate che hai visto fare (o fatto) con password o cifratura e come le correggeresti.

## Verifica del capitolo

1. Quali strumenti proteggono i dati di un portatile perso?
2. Cosa protegge e cosa non protegge una VPN?
3. Cosa significa cifratura end-to-end?
4. Perché disattivare la verifica dei certificati è un errore grave?
5. Cos'è la crittografia post-quantistica?

# Capitolo 10: Mettere insieme tutto e carriera

## Obiettivo del capitolo

Alla fine di questo capitolo avrai ripercorso come i pezzi del libro si combinano in TLS e in un messaggio sicuro, e conoscerai le strade professionali legate alla crittografia.

## 10.1 Mettere insieme i pezzi

Un esempio completo: invii un file riservato a un collega.

1. Generi una **chiave simmetrica casuale** e cifri il file con **AES-GCM** (veloce e autenticato).
2. Cifri quella chiave con la **chiave pubblica** del collega (asimmetrica).
3. **Firmi** il pacchetto con la tua chiave privata, così il collega sa che viene da te.
4. Il collega usa la sua **chiave privata** per ottenere la chiave simmetrica, decifra e **verifica la firma**.
5. La **fiducia** nelle chiavi pubbliche viene da un certificato o da una verifica diretta.

È lo schema alla base di TLS, della posta cifrata e della messaggistica sicura. Nella pratica non lo implementi a mano: usi strumenti che lo fanno per te.

## 10.2 La mappa del libro

- **hash** (cap. 2): integrità e impronte;
- **simmetrica** (cap. 3): dati;
- **asimmetrica e scambio** (cap. 4): chiavi;
- **firme e HMAC** (cap. 5): origine e integrità;
- **certificati** (cap. 6): fiducia;
- **TLS** (cap. 7): tutto insieme per il web;
- **password e segreti** (cap. 8): la parte umana;
- **strumenti reali** (cap. 9).

## 10.3 Carriera

La crittografia si incontra in molti ruoli, quasi mai come ricercatore puro. Per chi lavora in sicurezza:

- **sicurezza delle applicazioni**: usare bene le librerie e rivedere il codice;
- **sicurezza dell'infrastruttura**: PKI, gestione dei certificati, gestione dei segreti, cifratura dei dati;
- **ruoli di conformità**: scelte di cifratura rispetto a norme e standard;

- **ricerca e ingegneria crittografica**: richiede una solida base matematica.

Per approfondire gratuitamente: i corsi aperti di università (per esempio quelli di Stanford e MIT su piattaforme pubbliche), le raccomandazioni del NIST e di ENISA, la documentazione di OpenSSL, e le sfide **Cryptopals** e **CryptoHack**, dove si impara a riconoscere gli errori di implementazione in laboratori legali.

## 10.4 Esercizio pratico

**Progetto finale del libro.** Nella cartella `~/laboratorio`, crea `scambio_sicuro.md` e descrivi, con i comandi del libro che hai provato, il flusso con cui due persone di prova (Anna e Bruno) si scambiano un file:

1. Bruno genera la coppia di chiavi (capitolo 4) e condivide la pubblica;
2. Anna cifra il file con una chiave casuale (capitolo 3);
3. Anna firma il file (capitolo 5) e Bruno ne verifica la firma;
4. cosa garantisce che la pubblica di Bruno sia davvero sua? (capitolo 6);
5. quali rischi restano? (suggerimenti: chiave privata rubata, portatile infetto, metadati).

Poi prova a **eseguire** i passaggi tecnici tra due cartelle `anna` e `bruno` sul tuo computer. Scrivi in conclusione tre righe su ciò che ti ha sorpreso.

## Verifica del capitolo

1. Come si combinano simmetrica e asimmetrica in uno scambio sicuro?
2. Perché la firma si fa con la chiave privata?
3. Da dove viene la fiducia in una chiave pubblica?
4. Quali ruoli professionali usano la crittografia senza essere ricercatori?
5. Quali risorse gratuite permettono di approfondire?

## Conclusione del Libro 9

Hai visto come funzionano hash, cifratura simmetrica e asimmetrica, firme, certificati, TLS e gestione di password e segreti, e come si usano gli strumenti consolidati. Il messaggio da ricordare è semplice: la crittografia è potente quando si usano strumenti **collaudati**, chiavi **protette** e protocolli **aggiornati**, e fallisce quasi sempre per errori di uso, non di matematica.

L'ultimo passo è il Libro 10, **Specializzazione e carriera**: come scegliere un percorso, costruire un portfolio, prepararsi ai colloqui e continuare a imparare nel tempo.
