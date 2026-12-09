# Capitolo 1: Cos'è Linux

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è Linux, la differenza tra kernel e distribuzione, perché è così importante in cybersecurity, e avrai un sistema Ubuntu funzionante sul tuo computer Windows.

## 1.1 Dal Libro 1 al Libro 2

Nel Libro 1 hai imparato come comunicano i dispositivi: indirizzi IP, DNS, porte, router. Ma ogni dispositivo in rete esegue un sistema operativo, e la maggior parte dei server, dei router, dei dispositivi smart e degli strumenti di sicurezza usa Linux. Capire Linux significa capire la macchina che sta dall'altra parte della connessione.

In questo libro userai lo stesso metodo del Libro 1: lezioni brevi, esercizi pratici e una verifica per ogni capitolo. Ogni volta che possibile, collegheremo i comandi Linux a quelli di rete che già conosci.

## 1.2 Kernel e distribuzione

Linux, in senso stretto, è il **kernel**: il nucleo del sistema operativo. Gestisce la memoria, i processi, i dischi, i dispositivi e la rete. Fu creato nel 1991 da Linus Torvalds ed è **software libero** (open source): il codice è pubblico e chiunque può studiarlo, modificarlo e ridistribuirlo.

Il kernel da solo non basta per usare un computer. Serve una **distribuzione** (in breve "distro"): un insieme di kernel, strumenti di sistema, programmi, gestore dei pacchetti e configurazioni già pronti. Un'analogia: il kernel è il motore, la distribuzione è l'auto completa.

Le distribuzioni più note sono:

- **Debian**: molto stabile e diffusa nei server;
- **Ubuntu**: basata su Debian, la più semplice per chi parte da zero e con un'ottima documentazione;
- **Fedora** e **Red Hat Enterprise Linux**: famiglia molto usata nelle aziende;
- **Arch Linux**: per utenti esperti, molto personalizzabile;
- **Kali Linux** e **Parrot**: distribuzioni per la sicurezza, con strumenti di penetration testing già inclusi. Le incontrerai nei libri successivi.

In questo libro useremo **Ubuntu**. I comandi funzionano anche su Debian e sulle distribuzioni derivate.

## 1.3 Perché Linux conta in cybersecurity

- La grande maggioranza dei server che ospitano siti e servizi in cloud usa Linux. Per difenderli devi saperli leggere.

- Android usa il kernel Linux, e router, telecamere e molti dispositivi smart usano versioni di Linux per sistemi embedded.
- Moltissimi strumenti di sicurezza nascono per Linux e si usano dalla riga di comando.
- Lavorare da terminale permette di automatizzare i compiti e di vedere esattamente cosa fa il sistema, senza interfacce che nascondono i dettagli.

## 1.4 Come avere Linux sul tuo computer

Hai quattro opzioni principali:

- **WSL2** (Windows Subsystem for Linux): esegue un vero kernel Linux dentro Windows, senza reinstallare nulla. È gratuito e si installa in pochi minuti.
- **Macchina virtuale** (per esempio VirtualBox): un computer virtuale con il proprio sistema operativo. È più isolata, ed è la scelta migliore per i laboratori di sicurezza più avanti.
- **Doppio avvio** (dual boot): Linux installato accanto a Windows su una partizione separata. Offre più prestazioni ma comporta un rischio per i dati, quindi richiede un backup.
- **Live USB**: avvii Linux da una chiavetta, senza installarlo.

Per cominciare usa **WSL2 con Ubuntu**.

## 1.5 Installare WSL2 con Ubuntu

Servono Windows 10 (versione 2004 o successiva) oppure Windows 11, e la virtualizzazione abilitata nel computer, che di solito lo è già.

1. Cerca **PowerShell** nel menu Start, clic destro e **Esegui come amministratore**.
2. Digita `wsl --install`. Il comando scarica i componenti e installa Ubuntu come distribuzione predefinita.
3. Riavvia il computer quando richiesto.
4. Dopo il riavvio si apre una finestra Ubuntu che completa l'installazione. Scegli un **nome utente** (lettere minuscole, senza spazi) e una **password**. Mentre digiti la password non appare nulla, nemmeno asterischi: è normale.
5. Alla fine vedrai un prompt simile a `utente@pc:~$`. Da quel momento sei dentro Linux.

Se compare un errore sulla virtualizzazione, entra nel BIOS/UEFI del computer e attiva l'opzione di virtualizzazione (si chiama di solito "Intel Virtualization Technology" oppure "SVM Mode" nei processori AMD). Se il comando semplice non installa Ubuntu, prova con `wsl` `--install -d Ubuntu`.

Per riaprire Ubuntu in futuro, cerca **Ubuntu** nel menu Start.

## 1.6 Esercizio pratico

Nel terminale Ubuntu digita questi comandi uno alla volta e annota il risultato:

```
whoami
pwd
cat /etc/os-release
uname -r
```

Poi digita:

```
sudo apt update
```

Ti verrà chiesta la password che hai scelto. Il comando aggiorna l'elenco dei pacchetti disponibili. Lo approfondiremo nel capitolo 8.

Infine, apri PowerShell e digita `wsl --list --verbose`: nella colonna VERSION dovresti vedere il numero 2.

## Verifica del capitolo

1. Qual è la differenza tra kernel e distribuzione?
2. Cosa significa che Linux è software libero?
3. Perché Linux è importante in cybersecurity? Indica due motivi.
4. Quali sono due modi per avere Linux su un computer Windows, e quale hai scelto?
5. Perché la password non appare mentre la digiti nel terminale?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 2.

# Capitolo 2: Il terminale

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere il prompt, scrivere un comando con le sue opzioni, chiedere aiuto al sistema quando non ricordi qualcosa, e usare i trucchi che rendono il terminale veloce.

## 2.1 Shell e terminale

Il **terminale** è la finestra in cui scrivi i comandi. La **shell** è il programma che li interpreta e li esegue. Su Ubuntu la shell predefinita si chiama **Bash**. In pratica, i due termini si usano quasi come sinonimi.

Perché usare la riga di comando invece di un'interfaccia grafica? È più veloce una volta imparata, permette di combinare comandi e di automatizzare compiti, e funziona anche sui server, che spesso non hanno nessuna interfaccia grafica.

## 2.2 Il prompt

Quando apri il terminale vedi una riga simile a questa:

```
utente@pc:~$
```

Si legge così:

- **utente**: il tuo nome utente;
- **pc**: il nome del computer;
- **~**: la directory in cui ti trovi. Il simbolo `~` indica la tua cartella personale (home);
- **$**: indica che sei un utente normale. Se vedi `#`, sei l'utente amministratore **root**.

## 2.3 Com'è fatto un comando

Un comando ha di solito tre parti: il **nome**, le **opzioni** e gli **argomenti**.

```
ls -l /etc
```

Qui `ls` è il comando, `-l` è un'opzione (formato lungo) e `/etc` è l'argomento, cioè l'oggetto su cui agire. Tre regole importanti:

- Linux distingue **maiuscole e minuscole**: `File` e `file` sono due nomi diversi.
- Gli spazi separano le parti del comando. Se un nome contiene spazi, va messo tra virgolette.
- Più opzioni brevi si possono unire: `ls -l -a -h` equivale a `ls -lah`.

## 2.4 Chiedere aiuto

Nessuno ricorda tutti i comandi. Imparare a consultare la documentazione è una competenza fondamentale.

- `comando --help`: mostra un riassunto delle opzioni.
- `man comando`: apre il manuale completo. Si scorre con le frecce, si cerca con `/parola` e si esce con `q`.
- `whatis comando`: descrive il comando in una riga.

Per esempio, `man ls` ti mostra tutte le opzioni di `ls`.

## 2.5 Trucchi per andare più veloci

- **Tab**: completa automaticamente nomi di comandi e file. Premilo spesso.
- **Frecce su e giù**: scorrono i comandi già digitati.
- `history`: mostra l'elenco dei comandi usati.
- **Ctrl+R**: cerca nella cronologia mentre digiti.
- **Ctrl+C**: interrompe il comando in esecuzione.
- **Ctrl+L**, o il comando `clear`: pulisce lo schermo.
- **Ctrl+D**: esce dalla shell.

## 2.6 Comandi utili per conoscere il sistema

- `date`: data e ora;
- `hostname`: nome del computer;
- `uname -a`: informazioni sul kernel;
- `uptime`: da quanto tempo il sistema è acceso;
- `df -h`: spazio sui dischi, con unità leggibili;
- `free -h`: memoria usata e libera;
- `echo`: stampa un testo, per esempio `echo Ciao`.

## 2.7 Esercizio pratico

Prova questi comandi in Ubuntu:

```
date
hostname
uname -a
uptime
df -h
free -h
echo "Il mio primo comando"
```

Poi usa la documentazione:

```
ls --help
man ls
```

Cerca nel manuale cosa fanno le opzioni `-a`, `-h` e `-R`, poi esci con `q`. Infine prova il tasto Tab: digita `his` e premi Tab, poi Invio. Premi Ctrl+R e cerca un comando che hai usato prima.

## Verifica del capitolo

1. Qual è la differenza tra terminale e shell?
2. Cosa significa il simbolo `$` alla fine del prompt, e cosa il simbolo `#`?
3. Quali sono le tre parti di un comando?
4. Come puoi scoprire le opzioni di un comando che non conosci?
5. A cosa serve il tasto Tab?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 3.

# Capitolo 3: File e directory

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come è organizzato il filesystem di Linux, saprai muoverti tra le directory, creare, copiare, spostare ed eliminare file, e modificare un file di testo con nano.

## 3.1 Tutto è un file

In Linux quasi tutto è rappresentato da un file: documenti, programmi, configurazioni e persino i dispositivi. Anche le directory sono un tipo speciale di file.

A differenza di Windows, non esistono le lettere dei dischi come `C:`. Esiste un'**unica radice**, indicata con `/`, da cui parte tutto l'albero delle directory. Se colleghi un altro disco, compare in un punto dell'albero.

## 3.2 Le directory principali

- `/`: la radice di tutto il sistema.
- `/home`: le cartelle personali degli utenti (la tua è `/home/utente`).
- `/root`: la cartella personale dell'utente amministratore.
- `/etc`: i file di configurazione del sistema. È una directory molto importante per la sicurezza.
- `/var`: dati che cambiano nel tempo, come i log in `/var/log`.
- `/tmp`: file temporanei.
- `/bin` e `/usr/bin`: i programmi e i comandi di sistema.
- `/dev`: i dispositivi.
- `/proc`: informazioni sui processi e sul kernel, generate al volo.
- `/mnt`: punti dove si collegano altri dischi. In WSL, i dischi di Windows compaiono qui: `C:` diventa `/mnt/c`.

## 3.3 Percorsi assoluti e relativi

Un **percorso assoluto** parte dalla radice, per esempio `/home/utente/documenti`. Un **percorso relativo** parte dalla directory in cui ti trovi.

Alcuni simboli utili:

- `.` indica la directory corrente;
- `..` indica la directory superiore;
- `~` indica la tua home.

## 3.4 Muoversi e osservare

- `pwd`: mostra la directory corrente.
- `ls`: elenca i file. Le opzioni più usate sono `-l` (dettagli), `-a` (anche i file nascosti, che iniziano con un punto) e `-h` (dimensioni leggibili). Spesso si scrive `ls -lah`.
- `cd directory`: entra in una directory. `cd ..` sale di un livello, `cd ~` o solo `cd` torna alla home, `cd -` torna alla directory precedente.
- `tree`: mostra l'albero delle directory (si installa con `sudo apt install tree`).

## 3.5 Creare, copiare, spostare, eliminare

- `mkdir nome`: crea una directory. Con `mkdir -p a/b/c` crea anche le directory intermedie.
- `touch file`: crea un file vuoto o aggiorna la data di un file esistente.
- `cp origine destinazione`: copia un file. Per copiare una directory serve `cp -r`.
- `mv origine destinazione`: sposta un file. Serve anche per **rinominarlo**.
- `rm file`: elimina un file. Per una directory serve `rm -r`.
- `rmdir nome`: elimina una directory vuota.

Attenzione: in Linux **non esiste il cestino** nel terminale. Con `rm` un file sparisce definitivamente. Controlla sempre due volte il comando, soprattutto con `rm -r`, e non usarlo mai con percorsi che non capisci.

## 3.6 Modificare un file di testo con nano

**Nano** è un editor semplice, ideale per iniziare.

```
nano note.txt
```

Scrivi il testo, poi usa **Ctrl+O** e Invio per salvare e **Ctrl+X** per uscire. I comandi disponibili compaiono in basso nella schermata.

## 3.7 Esercizio pratico

Lavora nella tua home. Non usare `/mnt/c` per ora.

```
cd ~
mkdir -p laboratorio/reti laboratorio/note
cd laboratorio
touch reti/appunti.txt note/idee.txt
ls -R
cp note/idee.txt note/idee_copia.txt
mv note/idee_copia.txt reti/
ls -lah reti
```

Poi installa `tree` e osserva la struttura:

```
sudo apt install tree
tree ~/laboratorio
```

Scrivi qualche riga in `reti/appunti.txt` usando `nano`. Infine elimina la copia con `rm` `reti/idee_copia.txt` e verifica con `ls reti` che sia sparita. Torna alla home con `cd ~`.

## Verifica del capitolo

1. Cosa rappresenta il simbolo `/` all'inizio di un percorso?
2. In quale directory si trovano di solito i file di configurazione del sistema?
3. Qual è la differenza tra un percorso assoluto e uno relativo?
4. Come si rinomina un file da terminale?
5. Perché bisogna fare attenzione al comando `rm`?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 4.

# Capitolo 4: Leggere, cercare e combinare

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere il contenuto dei file, cercare testo e file, e combinare più comandi con le pipe e le redirezioni. È la base per analizzare log e configurazioni, un compito centrale in sicurezza.

## 4.1 Leggere i file

- `cat file`: mostra l'intero contenuto. Va bene per file corti.
- `less file`: mostra il file una pagina alla volta. Si scorre con le frecce, si cerca con `/parola` e si esce con `q`.
- `head file`: mostra le prime 10 righe. Con `head -n 5 file` ne mostra 5.
- `tail file`: mostra le ultime 10 righe. Con `tail -f file` segue il file in tempo reale, utile per i log.
- `wc -l file`: conta le righe di un file.

## 4.2 Cercare testo con grep

`grep` cerca le righe che contengono una parola o un modello.

```
grep root /etc/passwd
```

Le opzioni più utili sono:

- `-i`: ignora maiuscole e minuscole;
- `-n`: mostra il numero di riga;
- `-v`: mostra le righe che **non** contengono il testo;
- `-r`: cerca in tutti i file di una directory;
- `-c`: conta le righe trovate.

## 4.3 Cercare file con find

`find` cerca file e directory in base a nome, tipo, dimensione e molto altro.

```
find /etc -name "*.conf"
find ~ -type f -name "*.txt"
```

Con `-type f` cerca solo i file, con `-type d` solo le directory. Quando cerchi in zone dove non hai i permessi, compaiono molti messaggi "Permesso negato". Per nasconderli si aggiunge `2>/dev/null`, che vedremo sotto.

## 4.4 Le pipe: collegare i comandi

Il simbolo `|` (pipe) passa l'output di un comando come input del successivo. È come una catena di montaggio.

```
ls /etc | wc -l
```

Questo comando elenca i file di `/etc` e li conta. Alcuni comandi utili da collegare:

- `sort`: ordina le righe;
- `uniq -c`: conta le righe uguali consecutive (si usa dopo `sort`);
- `cut -d: -f1`: estrae una colonna, usando `:` come separatore;
- `head` e `tail`: prendono le prime o le ultime righe.

## 4.5 Le redirezioni

Normalmente l'output compare sullo schermo. Con le redirezioni puoi salvarlo in un file.

- `>`: scrive l'output in un file, **sovrascrivendolo**;
- `>>`: aggiunge l'output in fondo a un file;
- `<`: usa un file come input;
- `2>`: reindirizza i messaggi di errore. `2>/dev/null` li scarta.

Esempio:

```
ls /etc > elenco_etc.txt
```

Attenzione: `>` cancella il contenuto precedente del file. Se vuoi aggiungere, usa `>>`.

## 4.6 Esercizio pratico

Il file `/etc/passwd` contiene l'elenco degli utenti del sistema. Prova a leggerlo con questi comandi:

```
cat /etc/passwd
head -n 5 /etc/passwd
wc -l /etc/passwd
grep root /etc/passwd
cut -d: -f1 /etc/passwd
cut -d: -f1 /etc/passwd | sort | head
```

Poi cerca file di configurazione e contali:

```
find /etc -name "*.conf" 2>/dev/null | head
find /etc -name "*.conf" 2>/dev/null | wc -l
```

Infine salva un risultato in un file e leggilo:

```
cut -d: -f1 /etc/passwd | sort > ~/laboratorio/utenti.txt
less ~/laboratorio/utenti.txt
```

## Verifica del capitolo

1. Qual è la differenza tra `cat` e `less`?
2. Quale comando mostra le ultime righe di un file e lo segue in tempo reale?
3. A cosa serve il simbolo `|`?
4. Qual è la differenza tra `>` e `>>`?
5. Cosa fa `2>/dev/null` alla fine di un comando?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 5.

# Capitolo 5: Utenti e gruppi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come Linux gestisce gli utenti e i gruppi, cosa sono root e sudo, quali file contengono le informazioni sugli account, e perché il principio del minimo privilegio è alla base della sicurezza.

## 5.1 Un sistema multiutente

Linux nasce come sistema **multiutente**: più persone, e più servizi, possono usare lo stesso computer ognuno con i propri diritti. Ogni utente ha un nome e un numero identificativo, lo **UID**. Anche i gruppi hanno un numero, il **GID**.

L'utente più importante è **root**, con UID 0. Root può fare qualunque cosa sul sistema: leggere ogni file, installare programmi, cancellare dati, fermare servizi. Per questo è anche il bersaglio principale degli attaccanti.

## 5.2 Il principio del minimo privilegio

Un principio fondamentale della sicurezza è dare a ogni utente e a ogni programma **solo i permessi di cui ha bisogno**. Se lavori sempre come root, un errore di battitura o un programma malevolo ha il controllo totale del sistema. Se lavori come utente normale, i danni possibili sono molto più limitati.

Su Ubuntu l'account root è disattivato per l'accesso diretto. Si lavora da utente normale e si usa `sudo` solo quando serve.

## 5.3 Sudo

`sudo` (superuser do) esegue un singolo comando con i privilegi di root, chiedendo la **tua** password. Può usarlo solo chi appartiene al gruppo `sudo`. Ogni utilizzo viene registrato nei log, quindi resta traccia di chi ha fatto cosa.

```
sudo apt update
```

Regola pratica: usa `sudo` solo quando il comando lo richiede davvero, e leggi sempre il comando prima di confermare.

## 5.4 I file degli account

Le informazioni su utenti e gruppi sono in tre file di `/etc`:

- `/etc/passwd`: elenco degli utenti. Ogni riga ha campi separati da `:` (nome, password, UID, GID, descrizione, home, shell). Nonostante il nome, **non contiene le password**.
- `/etc/shadow`: contiene le password in forma cifrata (hash). Può essere letto solo da root, ed è uno dei file più sensibili del sistema.
- `/etc/group`: elenco dei gruppi e dei loro membri.

## 5.5 Comandi per gestire gli utenti

- `whoami`: mostra il tuo utente.
- `id`: mostra UID, GID e gruppi.
- `groups`: mostra i gruppi a cui appartieni.
- `sudo adduser nome`: crea un nuovo utente.
- `sudo passwd nome`: cambia la password di un utente.
- `sudo usermod -aG gruppo nome`: aggiunge l'utente a un gruppo. L'opzione `-a` è importante: senza di essa i gruppi esistenti vengono sostituiti.
- `sudo deluser nome`: elimina un utente. Con `--remove-home` elimina anche la sua cartella.
- `su - nome`: apre una sessione come un altro utente.

## 5.6 Esercizio pratico

Esplora il tuo utente:

```
whoami
id
groups
grep "^$USER" /etc/passwd
```

Prova a leggere il file delle password cifrate senza privilegi:

```
cat /etc/shadow
```

Dovresti ricevere "Permesso negato". Verifica poi i permessi del file:

```
ls -l /etc/shadow /etc/passwd
```

Crea un utente di prova, osservalo e poi eliminalo:

```
sudo adduser prova
id prova
grep prova /etc/passwd
sudo deluser --remove-home prova
```

Quando `adduser` chiede altri dati (nome completo, telefono, ecc.), puoi premere Invio per lasciarli vuoti.

## Verifica del capitolo

1. Che cos'è l'utente root, e perché è pericoloso lavorare sempre come root?
2. Cosa significa il principio del minimo privilegio?
3. Cosa fa `sudo`, e quale password richiede?
4. Quale file contiene le password cifrate, e perché può leggerlo solo root?

5. Perché nell'uso di `usermod -aG` è importante l'opzione `-a`?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 6.

# Capitolo 6: Permessi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere i permessi di un file, modificarli con `chmod` e `chown`, e capire perché una configurazione sbagliata dei permessi è una delle cause più comuni di problemi di sicurezza.

## 6.1 Chi può fare cosa

Ogni file e ogni directory in Linux ha un **proprietario**, un **gruppo** e tre tipi di permesso:

- **r** (read): lettura;
- **w** (write): scrittura o modifica;
- **x** (execute): esecuzione, se è un programma o uno script.

I permessi sono assegnati a tre categorie: il **proprietario** (user), il **gruppo** (group) e **tutti gli altri** (others).

## 6.2 Leggere l'output di ls -l

Con `ls -l` ogni riga ha questo aspetto:

```
-rwxr-xr-- 1 mario staff 1204 nov 24 10:15 script.sh
```

Si legge così:

- **-**: il tipo. `-` è un file normale, `d` una directory, `l` un collegamento;
- **rwx**: permessi del proprietario (lettura, scrittura, esecuzione);
- **r-x**: permessi del gruppo (lettura ed esecuzione);
- **r--**: permessi degli altri (solo lettura);
- **mario**: il proprietario;
- **staff**: il gruppo;
- il resto: dimensione, data e nome del file.

Per le **directory** i permessi hanno un significato un po' diverso: `r` permette di vederne l'elenco, `w` di creare o cancellare file al suo interno, `x` di entrarci.

## 6.3 Il formato numerico

Ogni permesso ha un valore: **r = 4**, **w = 2**, **x = 1**. Si sommano per ogni categoria. Per esempio `rwx` = 4+2+1 = 7, `r-x` = 4+1 = 5, `r--` = 4.

Così `rwxr-xr--` diventa **754**. I valori più usati sono:

- **644** (`rw-r--r--`): file normali, modificabili solo dal proprietario;

- **755** (`rwxr-xr-x`): programmi e directory;
- **600** (`rw-------`): file privati, come le chiavi;
- **700** (`rwx------`): directory private.

## 6.4 Modificare i permessi con chmod

`chmod` cambia i permessi, in due modi.

Con i numeri:

```
chmod 644 file.txt
chmod 755 script.sh
```

Con i simboli, dove `u` è il proprietario, `g` il gruppo, `o` gli altri e `a` tutti:

```
chmod u+x script.sh
chmod go-w file.txt
```

Con `-R` si applica ricorsivamente a una directory e al suo contenuto.

## 6.5 Cambiare proprietario con chown

`chown` cambia proprietario e gruppo. Di solito serve `sudo`.

```
sudo chown utente:gruppo file.txt
```

## 6.6 Permessi e sicurezza

Alcune regole pratiche:

- Non usare mai `chmod 777`. Significa che chiunque sul sistema può leggere, modificare ed eseguire il file. È una scorciatoia che apre la porta agli attacchi.
- I file sensibili, come le chiavi private, devono avere permessi restrittivi. Per esempio, SSH rifiuta una chiave privata con permessi troppo ampi.
- Un file di sistema modificabile da tutti permette a un attaccante di cambiare il comportamento del sistema.

Esiste anche un permesso speciale, chiamato **SUID** (compare come una `s` al posto della `x` del proprietario). Un programma con SUID viene eseguito con i privilegi del suo proprietario, anche se lo avvia un altro utente. È necessario per comandi come `passwd`, ma un SUID mal configurato è una classica via per ottenere privilegi di root. Lo ritroverai nei libri sulla sicurezza.

## 6.7 Esercizio pratico

Lavora nella tua home, non in `/mnt/c`: i file di Windows in WSL non gestiscono i permessi Linux allo stesso modo.

```
cd ~/laboratorio
echo "echo Ciao dal mio script" > ciao.sh
ls -l ciao.sh
./ciao.sh
```

Dovresti ricevere "Permesso negato", perché il file non è eseguibile. Rendilo eseguibile:

```
chmod u+x ciao.sh
ls -l ciao.sh
./ciao.sh
```

Prova poi permessi diversi e osserva il risultato in formato numerico:

```
touch segreto.txt
chmod 600 segreto.txt
stat -c '%a %n' segreto.txt
chmod 644 segreto.txt
stat -c '%a %n' segreto.txt
```

Infine confronta i permessi di questi file di sistema:

```
ls -l /etc/passwd /etc/shadow /usr/bin/passwd
```

Cerca la `s` nei permessi di `/usr/bin/passwd` e rispondi: perché ti sembra che questo comando abbia bisogno di un permesso speciale, dato che deve modificare un file che solo root può scrivere?

## Verifica del capitolo

1. Cosa significano le lettere r, w e x?
2. A cosa corrisponde il numero 755 in forma di lettere?
3. Perché `chmod 777` è sconsigliato?
4. Come rendi eseguibile uno script solo per il proprietario?
5. Cosa significa una `s` nei permessi di un programma?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 7.

# Capitolo 7: Processi e servizi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è un processo, come osservarlo e terminarlo, cos'è un servizio e come gestirlo con `systemctl`. Collegheremo questi concetti alle porte e ai servizi del Libro 1.

## 7.1 Cos'è un processo

Un **processo** è un programma in esecuzione. Ogni processo ha un numero identificativo, il **PID**, e un processo "padre" che lo ha avviato. Il primo processo avviato dal sistema, con PID 1, è `systemd`: tutti gli altri discendono da lui.

Nel Libro 1 usavi `tasklist` e `netstat -ano` in Windows per collegare una porta al programma che la usava. Qui lo stesso lavoro si fa con `ps` e `ss`.

## 7.2 Osservare i processi

- `ps aux`: elenca tutti i processi, con utente, PID, uso di CPU e memoria, e comando.
- `ps -ef`: un altro formato, che mostra anche il PID del processo padre.
- `top`: mostra i processi in tempo reale. Si esce con `q`.
- `htop`: una versione più comoda e colorata, che si installa con `sudo apt install htop`.
- `pgrep nome`: trova il PID di un programma dal nome.

Spesso si combina `ps` con `grep`:

```
ps aux | grep ssh
```

## 7.3 Terminare un processo

Per fermare un processo si invia un **segnale**.

- `kill PID`: invia il segnale SIGTERM, che chiede al programma di terminare in modo ordinato.
- `kill -9 PID`: invia SIGKILL, che lo termina subito senza lasciargli il tempo di salvare. Si usa solo quando il primo metodo non funziona.
- `pkill nome`: termina i processi in base al nome.

Prima di terminare un processo che non riconosci, cercalo online. Chiuderne uno di sistema può bloccare il computer.

## 7.4 Primo piano e sfondo

Un comando lanciato dal terminale occupa lo schermo finché non termina. Aggiungendo `&` lo avvii in **background**.

- `comando &`: avvia in background;

- `jobs`: elenca i lavori in background;
- **Ctrl+Z**: sospende il comando in primo piano;
- `bg` e `fg`: riportano un lavoro in background o in primo piano;
- **Ctrl+C**: interrompe il comando.

## 7.5 Servizi e systemd

Un **servizio** (o demone) è un programma che gira in background e offre una funzione al sistema: un server web, un server SSH, il sistema di log. Su Ubuntu i servizi sono gestiti da **systemd**, tramite il comando `systemctl`.

- `systemctl status nome`: stato del servizio;
- `sudo systemctl start nome`: avvia;
- `sudo systemctl stop nome`: ferma;
- `sudo systemctl restart nome`: riavvia;
- `sudo systemctl enable nome`: lo avvia automaticamente all'accensione;
- `sudo systemctl disable nome`: toglie l'avvio automatico;
- `systemctl list-units --type=service --state=running`: elenca i servizi attivi.

## 7.6 Perché i servizi contano per la sicurezza

Ogni servizio attivo che ascolta su una porta è un possibile punto d'ingresso. Lo hai visto nel capitolo 7 del Libro 1: porta aperta non vuol dire sempre pericolo, ma ogni servizio non necessario è una superficie d'attacco in più. La regola è la stessa: tieni attivi solo i servizi che ti servono e tienili aggiornati.

## 7.7 Esercizio pratico

Osserva i processi:

```
ps aux | head
ps aux | wc -l
top
```

Esci da `top` con `q`. Poi avvia un processo di prova e terminalo:

```
sleep 300 &
jobs
pgrep sleep
ps aux | grep sleep
kill PID
jobs
```

Sostituisci `PID` con il numero mostrato da `pgrep`. Poi guarda i servizi:

```
systemctl list-units --type=service --state=running
```

Se ricevi l'errore "System has not been booted with systemd", in WSL manca l'attivazione di systemd. Modifica il file di configurazione:

```
sudo nano /etc/wsl.conf
```

Scrivi queste due righe, salva ed esci:

```
[boot]
systemd=true
```

Poi apri PowerShell, digita `wsl --shutdown` e riapri Ubuntu. Ripeti il comando di prima.

## Verifica del capitolo

1. Cos'è un processo, e cos'è il PID?
2. Qual è la differenza tra `kill` e `kill -9`?
3. Come avvii un comando in background?
4. Cosa fa `systemctl enable`?
5. Perché ogni servizio attivo può essere un rischio per la sicurezza?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 8.

# Capitolo 8: Pacchetti e aggiornamenti

## Obiettivo del capitolo

Alla fine di questo capitolo saprai installare, aggiornare e rimuovere programmi con `apt`, capire cos'è un repository, e adottare le abitudini che mantengono il sistema aggiornato e sicuro.

## 8.1 Il gestore di pacchetti

In Linux i programmi non si scaricano di solito da siti diversi come in Windows. Si installano da un **repository**, un archivio ufficiale di software gestito dalla distribuzione. Lo strumento che li gestisce è il **gestore di pacchetti**. Su Ubuntu e Debian si chiama **apt**.

Un **pacchetto** è un programma già pronto, con l'elenco delle librerie che gli servono. Il gestore installa tutto in automatico, e lo aggiorna insieme al resto del sistema.

Altre famiglie di distribuzioni usano strumenti diversi con la stessa funzione: `dnf` su Fedora e Red Hat, `pacman` su Arch.

## 8.2 I comandi di apt

- `sudo apt update`: scarica l'elenco aggiornato dei pacchetti disponibili. **Non installa nulla.**
- `sudo apt upgrade`: installa le versioni più recenti dei pacchetti già presenti.
- `sudo apt install nome`: installa un pacchetto.
- `sudo apt remove nome`: lo rimuove, mantenendo le configurazioni. Con `purge` rimuove anche quelle.
- `sudo apt autoremove`: elimina i pacchetti installati come dipendenze e non più necessari.
- `apt search parola`: cerca pacchetti.
- `apt show nome`: mostra la descrizione e i dettagli di un pacchetto.
- `apt list --installed`: elenca i pacchetti installati.
- `apt list --upgradable`: elenca quelli aggiornabili.

La sequenza abituale per aggiornare il sistema è:

```
sudo apt update
sudo apt upgrade
```

## 8.3 I repository

Gli indirizzi dei repository sono configurati nella directory `/etc/apt/`. I repository ufficiali di Ubuntu sono già impostati. I pacchetti sono **firmati digitalmente**: apt verifica la firma prima di installarli, per essere sicuro che non siano stati alterati.

Se aggiungi repository di terze parti (per esempio i PPA di Ubuntu), ti affidi a un fornitore che non è la distribuzione. Aggiungili solo se ti fidi della fonte.

## 8.4 Aggiornamenti e sicurezza

Molti attacchi sfruttano vulnerabilità **già note** e già corrette dai produttori, in sistemi che nessuno ha aggiornato. Per questo aggiornare è una delle misure di sicurezza più efficaci e più economiche.

- Esegui `update` e `upgrade` con regolarità.
- Per gli aggiornamenti di sicurezza automatici puoi installare il pacchetto `unattended-upgrades`.
- Installa solo i programmi che usi davvero: ogni programma in più è codice in più da mantenere.
- Diffida dei comandi trovati online come `curl indirizzo | sudo bash`. Scaricano ed eseguono uno script con i massimi privilegi senza che tu lo abbia letto. Scarica prima lo script, leggilo, poi eseguilo.

## 8.5 Esercizio pratico

Aggiorna il sistema:

```
sudo apt update
apt list --upgradable
sudo apt upgrade
```

Installa e osserva un pacchetto:

```
apt show htop
sudo apt install htop
htop
```

Esci da `htop` con `q`. Poi esplora:

```
apt list --installed | wc -l
apt policy tree
```

Il comando `apt policy` mostra da quale repository proviene il pacchetto. Infine rimuovi `htop` e pulisci:

```
sudo apt remove htop
sudo apt autoremove
```

## Verifica del capitolo

1. Cos'è un repository?
2. Qual è la differenza tra `apt update` e `apt upgrade`?
3. Perché i pacchetti firmati digitalmente sono più sicuri?
4. Perché aggiornare il sistema è una misura di sicurezza?
5. Perché è rischioso eseguire un comando come `curl indirizzo | sudo bash` senza leggerlo?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 9.

# Capitolo 9: La rete da Linux

## Obiettivo del capitolo

Alla fine di questo capitolo saprai usare da Linux gli strumenti di rete che conoscevi da Windows, collegando il Libro 1 a questo libro. Imparerai inoltre le basi di SSH e del firewall di Linux.

## 9.1 Dai comandi di Windows a quelli di Linux

Gli strumenti sono diversi, ma i concetti sono quelli del Libro 1. Questa è la corrispondenza principale:

- `ipconfig` diventa `ip addr` (oppure `ip -br addr` per un riassunto);
- `route print` diventa `ip route`;
- `arp -a` diventa `ip neigh`;
- `netstat -an` diventa `ss -tuln`;
- `tracert` diventa `traceroute`;
- `nslookup` si usa anche in Linux, oppure `dig`;
- `ping` esiste in entrambi, ma in Linux continua all'infinito: usa `ping -c 4` per fermarlo dopo quattro pacchetti.

## 9.2 Indirizzi e rotte

```
ip -br addr
ip route
```

Il primo comando mostra le interfacce di rete e i loro indirizzi IP. Il secondo mostra la tabella di instradamento. La riga che inizia con `default via` indica il **gateway**: lo stesso concetto del capitolo 8 del Libro 1.

Il file `/etc/resolv.conf` contiene i server DNS usati dal sistema.

Una nota importante su WSL2: di default l'indirizzo di Ubuntu non è sulla rete di casa, ma in una rete virtuale creata da Windows, che fa da router con il **NAT** che già conosci. Per questo l'indirizzo che vedi in Linux è diverso da quello che vedi in Windows.

## 9.3 Porte e connessioni con ss

`ss` è lo strumento moderno per vedere socket e porte. Le opzioni più usate:

- `-t`: connessioni TCP;
- `-u`: UDP;
- `-l`: solo le porte in ascolto;
- `-n`: numeri invece dei nomi;

- `-p`: mostra il processo (richiede `sudo` per vedere tutti).

```
ss -tuln
sudo ss -tulpn
```

Ritroverai le porte del capitolo 7 del Libro 1: 22 per SSH, 80 e 443 per il web, 53 per il DNS.

## 9.4 Verificare la raggiungibilità

```
ping -c 4 8.8.8.8
ping -c 4 www.wikipedia.org
curl -I https://www.wikipedia.org
```

`curl` fa richieste web da riga di comando. L'opzione `-I` mostra solo le intestazioni della risposta (HTTP header), utile per controllare che un sito risponda e quale server usi.

Per il DNS puoi installare `dig` con `sudo apt install dnsutils`, e poi usare:

```
dig www.wikipedia.org +short
```

## 9.5 SSH: l'accesso remoto sicuro

**SSH** (Secure Shell) permette di collegarsi in modo cifrato al terminale di un altro computer. È il modo normale di amministrare i server Linux. Il servizio ascolta di default sulla porta **22**.

```
ssh utente@indirizzo
```

Oltre alla password, SSH supporta l'autenticazione con **coppia di chiavi**, molto più sicura:

- la **chiave privata** resta sul tuo computer e **non va mai condivisa**;
- la **chiave pubblica** si copia sul server, nel file `~/.ssh/authorized_keys`.

Per creare la coppia:

```
ssh-keygen -t ed25519
```

La directory `~/.ssh` deve avere permessi 700 e la chiave privata 600, come visto nel capitolo 6. Con una chiave si può disattivare l'accesso con password, riducendo il rischio di attacchi a tentativi.

## 9.6 Il firewall con ufw

Su Ubuntu il firewall si gestisce in modo semplice con **ufw** (Uncomplicated Firewall).

```
sudo ufw status
sudo ufw allow 22/tcp
sudo ufw enable
```

Una regola essenziale: **prima di attivare il firewall su un server a cui ti colleghi da remoto, consenti SSH** con la riga `allow 22/tcp`. Altrimenti blocchi la tua stessa connessione e non riesci più a rientrare. In WSL il firewall è di solito inattivo: puoi guardare lo stato, ma non serve attivarlo per gli esercizi.

## 9.7 Esercizio pratico

Esplora la rete della tua macchina Linux:

```
ip -br addr
ip route
cat /etc/resolv.conf
ping -c 4 8.8.8.8
ping -c 4 www.wikipedia.org
ss -tuln
curl -I https://www.wikipedia.org
```

Annota: qual è il tuo indirizzo IP in Linux? Qual è il gateway? È uguale all'indirizzo IP che vedi in Windows con `ipconfig`?

Poi installa gli strumenti DNS e fai una ricerca:

```
sudo apt install dnsutils
dig www.wikipedia.org +short
```

Infine crea una coppia di chiavi SSH e osserva i file generati:

```
ssh-keygen -t ed25519 -C "laboratorio"
ls -l ~/.ssh
cat ~/.ssh/id_ed25519.pub
```

Puoi premere Invio per accettare il percorso proposto. Mostra solo la chiave pubblica, che termina con `.pub`: la chiave privata non va mai mostrata né condivisa.

## Verifica del capitolo

1. Quale comando Linux corrisponde a `ipconfig` di Windows?
2. In quale riga di `ip route` trovi il gateway?
3. Cosa fa l'opzione `-c 4` nel comando `ping`?
4. Qual è la differenza tra chiave pubblica e chiave privata in SSH?
5. Perché bisogna consentire SSH prima di attivare un firewall su un server remoto?

Scrivi le risposte su un foglio e, per ogni dubbio, rileggi il paragrafo corrispondente prima di passare al capitolo 10.

# Capitolo 10: Log e script Bash

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere i log del sistema, cercare eventi importanti, e automatizzare piccoli compiti con script Bash. Questo capitolo chiude il Libro 2 e prepara il Libro 3, dedicato ai fondamenti della sicurezza.

## 10.1 I log: la memoria del sistema

I **log** sono i registri in cui il sistema e i servizi annotano ciò che accade: avvii, errori, accessi, uso di `sudo`, installazioni. In sicurezza sono preziosi: sono il primo posto dove cercare le tracce di un problema o di un attacco.

I log tradizionali si trovano in `/var/log`. I file più comuni sono:

- `/var/log/syslog`: messaggi generali del sistema;
- `/var/log/auth.log`: accessi e uso di `sudo`;
- `/var/log/kern.log`: messaggi del kernel;
- `/var/log/dpkg.log` e `/var/log/apt/history.log`: installazioni e aggiornamenti di pacchetti.

Non tutti i file sono presenti in tutte le installazioni: in WSL o in sistemi minimali alcuni possono mancare, e i messaggi sono gestiti da `journalctl`.

## 10.2 journalctl

`journalctl` legge il registro centralizzato di systemd.

- `journalctl -n 20`: ultime 20 voci;
- `journalctl -b`: messaggi dall'ultimo avvio;
- `journalctl -u nome`: messaggi di un servizio, per esempio `journalctl -u ssh`;
- `journalctl -p err`: solo errori e messaggi più gravi;
- `journalctl --since "1 hour ago"`: dall'ultima ora;
- `journalctl -f`: segue i messaggi in tempo reale.

## 10.3 Analizzare i log

Qui tornano utili `grep`, `sort`, `uniq`, `wc` e le pipe del capitolo 4. Alcuni esempi:

```
grep -i "failed" /var/log/auth.log
grep " install " /var/log/dpkg.log | tail -5
journalctl -p err -b | wc -l
```

Per contare le occorrenze più frequenti, per esempio gli indirizzi che compaiono più spesso, si combina:

```
comando | sort | uniq -c | sort -nr | head
```

Cercare tentativi di accesso falliti, orari anomali e uso inatteso di `sudo` è una delle prime attività di un analista di sicurezza.

## 10.4 Il tuo primo script Bash

Uno **script** è un file di testo con una sequenza di comandi, che si esegue come un programma. Serve per automatizzare compiti ripetitivi.

Un script Bash segue queste regole:

- la prima riga è `#!/bin/bash`, che indica quale shell usare;
- il file deve essere reso eseguibile con `chmod +x`;
- si avvia con `./nome_script.sh`;
- le righe che iniziano con `#` sono commenti.

Esempio di script che controlla se un host risponde:

```
#!/bin/bash
# check_rete.sh - controlla se un host e' raggiungibile
host="${1:-8.8.8.8}"
if ping -c 1 -W 2 "$host" > /dev/null 2>&1; then
    echo "$host raggiungibile"
else
    echo "$host NON raggiungibile"
fi
```

In questo script compaiono tre concetti importanti:

- le **variabili**: `host="..."` assegna un valore, `"$host"` lo legge;
- gli **argomenti**: `$1` è il primo argomento passato allo script. Se non c'è, il valore predefinito qui è `8.8.8.8`;
- la **condizione** `if ... then ... else ... fi`: esegue azioni diverse in base al risultato di un comando.

## 10.5 I cicli

Il ciclo `for` ripete un'azione per ogni elemento di un elenco.

```
#!/bin/bash
for host in 8.8.8.8 1.1.1.1 www.wikipedia.org; do
    if ping -c 1 -W 2 "$host" > /dev/null 2>&1; then
        echo "OK   $host"
    else
        echo "FAIL $host"
    fi
done
```

Ogni comando restituisce un **codice di uscita**: 0 significa successo, qualsiasi altro valore indica un errore. Puoi leggerlo con `$?` subito dopo il comando.

## 10.6 Buone pratiche per gli script

- Metti sempre le variabili tra virgolette, come `"$host"`, per evitare problemi con gli spazi.
- Prova gli script con valori innocui prima di usarli su dati reali.
- Non eseguire mai uno script scaricato senza averlo letto.
- Non usare `sudo` negli script se non è necessario.

## 10.7 Esercizio pratico

Prima guarda i log:

```
journalctl -n 20
journalctl -p err -b
grep " install " /var/log/dpkg.log | tail -5
```

Poi crea il tuo primo script. Apri l'editor con:

```
mkdir -p ~/laboratorio/script
nano ~/laboratorio/script/check_rete.sh
```

Copia lo script del paragrafo 10.4, salva con Ctrl+O e Invio, esci con Ctrl+X. Poi rendilo eseguibile e provalo:

```
chmod +x ~/laboratorio/script/check_rete.sh
~/laboratorio/script/check_rete.sh
~/laboratorio/script/check_rete.sh www.wikipedia.org
~/laboratorio/script/check_rete.sh 10.255.255.1
```

Il primo comando usa l'indirizzo predefinito, il secondo un nome, il terzo un indirizzo che quasi certamente non risponde.

Come sfida, scrivi uno script `porte_aperte.sh` che stampi il numero di porte in ascolto sul tuo sistema. Ti serve questo comando:

```
ss -tuln | tail -n +2 | wc -l
```

Aggiungi la riga `#!/bin/bash`, un `echo` che spieghi il risultato, e rendi lo script eseguibile.

## Verifica del capitolo

1. Perché i log sono importanti per la sicurezza?
2. Quale comando mostra solo gli errori dall'ultimo avvio?
3. Cosa indica la prima riga `#!/bin/bash` di uno script?
4. Cosa significa il codice di uscita 0 di un comando?
5. Perché non bisogna mai eseguire uno script scaricato senza averlo letto?

**Conclusione del Libro 2**

Con questo capitolo hai completato le basi di Linux: il terminale, il filesystem, la ricerca e le pipe, utenti e permessi, processi e servizi, pacchetti, rete e script. Insieme al Libro 1 hai ora le due competenze su cui si regge quasi tutta la cybersecurity: capire come comunicano i sistemi e saperli usare dalla riga di comando.

Il passo successivo è il Libro 3, **Fondamenti di sicurezza**: minacce, crittografia, controllo degli accessi e gestione del rischio, con gli esercizi pratici costruiti sulle basi che hai appena imparato.

## Appendice: Riepilogo dei comandi

**Orientamento e aiuto**

- `pwd`: directory corrente;
- `ls -lah`: elenco dettagliato, con file nascosti;
- `cd`: cambia directory;
- `man comando`, `comando --help`: documentazione;
- `history`: comandi già usati;
- `clear`: pulisce lo schermo.

**File e directory**

- `mkdir -p`: crea directory;
- `touch`: crea un file vuoto;
- `cp`, `mv`: copia e sposta (o rinomina);
- `rm`, `rm -r`: elimina file e directory;
- `nano`: modifica un file di testo;
- `tree`: mostra l'albero delle directory.

**Lettura e ricerca**

- `cat`, `less`, `head`, `tail -f`: leggere file;
- `wc -l`: conta le righe;
- `grep -i -n -v -r`: cerca testo;
- `find`: cerca file;
- `sort`, `uniq -c`, `cut`: elaborare testo;
- `|`, `>`, `>>`, `2>/dev/null`: pipe e redirezioni.

**Utenti e permessi**

- `whoami`, `id`, `groups`: chi sei;
- `sudo`: esegui come amministratore;
- `adduser`, `deluser`, `usermod -aG`: gestire utenti;
- `chmod`, `chown`: permessi e proprietà;
- `stat -c '%a %n'`: permessi in formato numerico.

**Processi e servizi**

- `ps aux`, `top`, `pgrep`: osservare i processi;
- `kill`, `kill -9`, `pkill`: terminare processi;
- `systemctl status/start/stop/restart/enable/disable`: gestire servizi;
- `journalctl`: leggere i log.

**Pacchetti**

- `sudo apt update`: aggiorna l'elenco dei pacchetti;
- `sudo apt upgrade`: installa gli aggiornamenti;
- `sudo apt install/remove`: installa e rimuove;
- `apt search`, `apt show`, `apt policy`: informazioni.

**Rete**

- `ip -br addr`, `ip route`, `ip neigh`: indirizzi, rotte, vicini;
- `ss -tulpn`: porte e connessioni;
- `ping -c 4`, `traceroute`, `dig`, `curl -I`: diagnosi;
- `ssh`, `ssh-keygen`: accesso remoto;
- `sudo ufw status/allow/enable`: firewall.
