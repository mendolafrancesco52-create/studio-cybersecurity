# Capitolo 1: L'incidente dall'inizio alla fine

## Obiettivo del capitolo

Alla fine di questo capitolo saprai descrivere come si svolge la risposta a un incidente, chi fa cosa e quali decisioni vanno prese nelle prime ore.

## 1.1 Dal Libro 7 al lavoro vero

Nel Libro 7 hai visto le fasi della gestione di un incidente. Qui entri nei dettagli pratici: come si raccolgono le prove, come si ricostruisce cosa è successo e come si scrive un rapporto che qualcuno userà davvero.

Una premessa: **l'obiettivo non è "fare l'eroe"**, ma ridurre i danni, capire e ripristinare, senza distruggere informazioni che servono. In un incidente reale ti muovi insieme ad altre persone e segui una procedura.

## 1.2 Le fasi, in pratica

1. **Preparazione**: piani, contatti, strumenti, log attivi (capitolo 2).
2. **Rilevamento e analisi iniziale**: l'avviso è reale? quanto è grave?
3. **Contenimento**: limitare il danno e la diffusione (capitolo 3).
4. **Acquisizione delle prove**: raccogliere ciò che serve prima che si perda (capitolo 4).
5. **Analisi**: ricostruire la sequenza dei fatti (capitoli 5-8).
6. **Eliminazione e ripristino**: rimuovere la causa e riportare i sistemi alla normalità.
7. **Comunicazione e rapporto** (capitolo 9).
8. **Lezioni apprese**.

Le fasi non sono sempre in questo ordine: contenimento e acquisizione si intrecciano, e durante l'analisi emergono nuovi sistemi coinvolti.

## 1.3 I ruoli

- **Coordinatore dell'incidente** (*incident commander*): decide le priorità e tiene il filo.
- **Analisti** (tecnici): indagano e contengono.
- **Referente dei sistemi** (amministratori): conosce l'ambiente e fa i cambiamenti.
- **Legale e conformità**: obblighi di notifica, prove, contratti.
- **Comunicazione**: messaggi a dipendenti, clienti, stampa.
- **Direzione**: decisioni di business (per esempio fermare un servizio).
- **Scriba**: tiene la cronologia in tempo reale.

In un'organizzazione piccola una persona può avere più ruoli, ma è utile che **qualcuno scriva** mentre gli altri agiscono.

## 1.4 La gravità

Si classifica l'incidente (per esempio bassa, media, alta, critica) in base a: dati coinvolti, sistemi importanti, diffusione, impatto sul servizio, obblighi di legge. La classificazione guida chi avvisare e con che urgenza, e può cambiare man mano che si scoprono fatti nuovi.

## 1.5 I principi da ricordare

- **sicurezza delle persone** e **continuità** prima di tutto;
- **non peggiorare** la situazione;
- **preservare le prove**;
- **documentare** ogni azione;
- **comunicare** con chiarezza e senza speculare;
- **seguire il piano**, e adattarlo con giudizio.

## 1.6 Esercizio pratico

Esercizio di scrittura. Scegli un incidente pubblico del passato (per esempio un attacco ransomware a un'organizzazione, descritto in un rapporto ufficiale o in un'analisi di una società di sicurezza). Leggilo e compila nel quaderno:

1. cronologia in dieci righe;
2. ruoli che sarebbero serviti;
3. due decisioni difficili che l'organizzazione ha dovuto prendere;
4. una cosa che ha funzionato e una che avrebbe potuto essere fatta meglio.

## Verifica del capitolo

1. Quali sono le fasi della risposta a un incidente?
2. Perché è utile avere uno scriba?
3. Da cosa dipende la gravità di un incidente?
4. Perché non si deve peggiorare la situazione?
5. Quali ruoli, oltre ai tecnici, partecipano a un incidente?

# Capitolo 2: Preparazione

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cosa preparare prima di un incidente: contatti, playbook, strumenti e il modello di cronologia.

## 2.1 Perché prepararsi

Durante un incidente c'è stress, poco tempo e informazioni incomplete. Tutto ciò che hai deciso **prima** funziona meglio di ciò che improvvisi **durante**. Le organizzazioni che gestiscono bene gli incidenti sono quelle che si sono esercitate.

## 2.2 Cosa preparare

- **elenco dei contatti**, anche fuori orario: responsabili, amministratori, legale, assicurazione, fornitori critici, autorità competenti (per esempio il CSIRT nazionale);
- **chi decide cosa** (e chi lo sostituisce);
- **playbook** per i casi più probabili (Libro 7, capitolo 7): account compromesso, phishing, ransomware, perdita di un dispositivo, fuga di dati;
- **canale di comunicazione alternativo**, perché la posta o la chat aziendale potrebbero essere compromesse;
- **inventario dei sistemi** e dei dati importanti;
- **backup** testati;
- **log** attivi e conservati abbastanza a lungo (Libro 7, capitolo 2);
- **kit di strumenti** (capitolo 4);
- **modelli** pronti: cronologia, scheda d'incidente, rapporto, comunicazioni.

## 2.3 Il kit di risposta

Un portatile o una chiavetta **pulita** con: strumenti di acquisizione, strumenti di analisi, hash e documentazione, supporti vuoti per le copie, cavi, un quaderno cartaceo. L'importante è che i tuoi strumenti **non vengano modificati** dai sistemi sospetti e che tu li abbia già provati.

## 2.4 La cronologia dell'incidente

È il documento più importante durante l'incidente. Ogni riga ha: **data e ora (con fuso orario, meglio UTC)**, **chi**, **cosa è stato fatto o osservato**, **fonte** e, se serve, **perché**. Esempio:

```
 2026-11-26 10:30 UTC | Anna | Isolato PC-VENDITE-02 dalla rete |
 motivo: possibile compromissione dell'utente paola | ticket INC-0042
```

## 2.5 Esercizio pratico

Nel quaderno crea tre modelli:

1. **cronologia**: tabella con colonne ora (UTC), chi, azione/osservazione, fonte, note;
2. **scheda d'incidente** (Libro 7, capitolo 7);
3. **elenco contatti** di un'organizzazione immaginaria, con ruolo, sostituto e canale alternativo.

Poi scrivi un **playbook di sei passi** per "dipendente segnala di aver aperto un allegato sospetto" e provalo con un collega, o a voce da solo, cronometrando quanto ci metti a rispondere alle domande chiave: chi avvisi? cosa isoli? cosa conservi?

## Verifica del capitolo

1. Perché ci si prepara prima dell'incidente?
2. Cosa contiene il kit di risposta?
3. Cosa registra ogni riga della cronologia?
4. Perché serve un canale di comunicazione alternativo?
5. Perché il fuso orario è importante nella cronologia?

# Capitolo 3: Triage e contenimento

## Obiettivo del capitolo

Alla fine di questo capitolo saprai valutare la portata iniziale di un incidente, scegliere come contenerlo e raccogliere le informazioni volatili con un metodo ordinato.

## 3.1 La portata (scoping)

Prima di agire, cerca di rispondere: **quali sistemi e account** sono coinvolti? **da quando**? **che dati** sono a rischio? **l'avversario è ancora presente**? Le prime risposte sono incomplete e vanno riviste.

## 3.2 Le opzioni di contenimento

- **isolare** un computer dalla rete (togliere il cavo, disattivare la rete, regole sul firewall, isolamento tramite EDR);
- **disattivare** o **reimpostare** account e sessioni compromessi;
- **bloccare** indirizzi o domini sul firewall o sul DNS;
- **segmentare** per limitare la diffusione;
- **fermare** un servizio o un'applicazione;
- **spegnere**: ultima risorsa, perché si perdono i dati volatili.

La scelta dipende da gravità, impatto sul servizio e rischio di perdere prove. Spesso si combinano più azioni, e **ogni azione va scritta nella cronologia**.

## 3.3 Contenere senza avvisare l'avversario

A volte un contenimento improvviso spinge un avversario a cambiare comportamento, a cancellare tracce o ad accelerare i danni. In incidenti complessi si può scegliere di **osservare per un po'** e preparare un contenimento **coordinato** su tutti i sistemi insieme. La decisione spetta al responsabile, con il rischio chiaro.

## 3.4 Informazioni volatili

Alcune informazioni spariscono con lo spegnimento o col tempo: **processi in esecuzione**, **connessioni di rete**, **utenti collegati**, **memoria**, **cache**. Si raccolgono **prima** di spegnere, con strumenti fidati e con il minor impatto possibile, annotando **ora, comando e autore**.

## 3.5 Esercizio pratico

Sul **tuo** sistema Ubuntu (WSL2 o VM di laboratorio), crea lo script `raccolta.sh`, che raccoglie alcune informazioni volatili in un unico file con data in UTC e calcola un hash di controllo:

```
 #!/bin/bash
 OUT="raccolta_$(hostname)_$(date -u +%Y%m%dT%H%M%SZ).txt"
 {
   echo "== DATA UTC =="; date -u
   echo "== SISTEMA =="; uname -a
   echo "== UTENTI CONNESSI =="; who
   echo "== ULTIMI ACCESSI =="; last -n 10
   echo "== PROCESSI =="; ps aux
   echo "== CONNESSIONI =="; ss -tunap
   echo "== INTERFACCE =="; ip a
 } > "$OUT" 2>&1
 sha256sum "$OUT" > "$OUT.sha256"
 echo "creato $OUT"
```

Eseguilo con `bash raccolta.sh`. Poi verifica l'integrità con `sha256sum -c` `raccolta_*.sha256` e leggi il risultato. Alcuni comandi possono avere output vuoto o limitato in WSL: è normale. Annota nel quaderno:

1. quali informazioni hai raccolto e quali sono volatili;
2. perché si scrive il risultato **su un file e non solo a schermo**;
3. perché si calcola l'hash subito;
4. dove salveresti il file in un incidente reale (**non** sul disco del sistema indagato, ma su un supporto separato).

**Riflessione:** scrivi tre situazioni (una per ogni livello di gravità) e la forma di contenimento che sceglieresti, con il rischio di ciascuna.

## Verifica del capitolo

1. Cosa significa scoping?
2. Quali sono le opzioni di contenimento?
3. Perché spegnere è l'ultima risorsa?
4. Quali sono esempi di informazioni volatili?
5. Perché si salvano gli output su un supporto separato?

# Capitolo 4: Acquisizione delle prove

## Obiettivo del capitolo

Alla fine di questo capitolo saprai fare una copia forense di un disco (in laboratorio), verificarla con un hash e documentare la catena di custodia.

## 4.1 Il principio

Si lavora **sempre su copie**, non sull'originale. La copia deve essere **bit a bit** (include anche lo spazio non allocato, dove restano tracce di file cancellati) e **verificata con un hash**. L'originale va conservato intatto.

## 4.2 Ordine di volatilità

Dalla più volatile alla meno:

1. registri e cache del processore;
2. **memoria** (RAM);
3. stato della **rete** e dei processi;
4. **disco**;
5. log remoti e backup;
6. dati archiviati.

Si raccoglie in quest'ordine, perché ciò che sparisce prima va preso per primo (Libro 7, capitolo 8).

## 4.3 Strumenti

- **dd** o **dc3dd**: copiano un dispositivo in un file immagine (Linux);
- **FTK Imager** (gratuito, Windows): crea immagini di dischi e può acquisire la memoria;
- **WinPmem**, **DumpIt**, **LiME** (Linux): acquisizione della memoria;
- **write blocker**: dispositivo o software che impedisce di scrivere sul disco originale durante la copia. Nel lavoro reale è fondamentale.

In un incidente reale l'acquisizione è un compito per **persone formate**, perché un errore può invalidare le prove. Qui ti eserciti su **dati di prova** creati da te.

## 4.4 L'hash e la catena di custodia

Subito dopo la copia calcoli l'**hash** (SHA-256) dell'originale e della copia: devono coincidere. L'hash dimostra che da quel momento il file non è cambiato. La **catena di custodia** è il registro di chi ha avuto le prove, quando, perché e dove sono state conservate, con firma. Senza di essa le prove possono perdere valore, anche in sede legale.

## 4.5 Esercizio pratico

Creiamo un finto "disco" di 8 MB con due file, poi lo copiamo come farebbe un analista. In Ubuntu (WSL2), nella cartella `~/laboratorio`:

```
 mkdir -p src
 echo "documento riservato di prova" > src/relazione.txt
 echo "appunti di prova" > src/appunti.txt
 mke2fs -q -t ext4 -d src immagine.img 8M
 ls -l immagine.img
```

La riga con `mke2fs` crea un file `immagine.img` che si comporta come un piccolo disco con file system ext4 e con i due file dentro. Ora la copia forense e la verifica:

```
 dd if=immagine.img of=copia.img bs=4M status=none
 sha256sum immagine.img copia.img
```

Gli hash devono essere **uguali**. Poi modifica una sola lettera nella copia e confronta di nuovo:

```
 printf 'X' | dd of=copia.img bs=1 seek=5000 conv=notrunc status=none
 sha256sum immagine.img copia.img
```

Annota nel quaderno: cosa succede agli hash e perché dimostrano l'integrità. Infine compila una **scheda di catena di custodia** con: descrizione della prova, hash, data e ora (UTC), chi l'ha acquisita, con quale strumento, dove è conservata e chi l'ha poi maneggiata. **Metti al sicuro**`immagine.img`: ti serve nel capitolo 5.

## Verifica del capitolo

1. Perché si lavora su copie e non sull'originale?
2. Cos'è l'ordine di volatilità?
3. A cosa serve un write blocker?
4. Cosa dimostra l'hash di una copia?
5. Cosa registra la catena di custodia?

# Capitolo 5: Analisi del file system e file

**cancellati**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare cosa succede quando un file viene cancellato, come si trovano le tracce in un'immagine e quali strumenti gratuiti si usano.

## 5.1 Cosa significa "cancellare"

Quando cancelli un file, di solito il sistema **non cancella i dati**: marca come libero lo spazio e rimuove il riferimento nell'elenco dei file. Finché quello spazio non viene riutilizzato, **i contenuti restano** sul disco. Analogia: togliere una scheda dal catalogo della biblioteca, ma lasciare il libro sullo scaffale.

Per questo chi indaga può spesso ritrovare file cancellati, e per questo chi vuole davvero distruggere un dato usa una **cancellazione sicura** o la **cifratura** del disco (Libro 9).

## 5.2 Strumenti

- **Autopsy** (gratuito, con interfaccia grafica) e **The Sleuth Kit** (strumenti da riga di comando come `mmls`, `fls`, `icat`): analizzano immagini di dischi, mostrano file e file cancellati, costruiscono timeline.
- **debugfs**: strumento incluso con i file system ext2/3/4, utile per le prove su Linux.
- **Moduli di analisi di Autopsy**: ricerca per parole chiave, hash noti, recupero di file, cronologia del browser.

## 5.3 I tempi dei file (MAC times)

Ogni file ha date: **M**odificazione, **A**ccesso, **C**ambio dei metadati (o creazione, secondo il sistema). Sono la base della **timeline**: permettono di ricostruire quando i file sono stati creati, letti o cambiati. Attenzione: un avversario può alterarli, e alcuni sistemi non aggiornano sempre l'accesso. Si interpretano con cautela, incrociando altre fonti.

## 5.4 Esercizio pratico

Lavora sulla copia `immagine.img` del capitolo 4 (o su una copia ulteriore). Sull'immagine **originale lavora in sola lettura**: userai una copia di lavoro.

```
 cp immagine.img prova.img
 debugfs -R "ls -l /" prova.img
```

Vedi i due file con data, dimensione e numero di inode. Ora **cancella** un file dall'immagine di lavoro:

```
 debugfs -w -R "rm /relazione.txt" prova.img
 debugfs -R "ls -l /" prova.img
```

Il file non compare più. Cerchiamo le tracce con l'opzione che mostra anche le voci cancellate:

```
 debugfs -R "ls -d /" prova.img
```

Compare una voce tra parentesi angolari, come `<13> relazione.txt`: è un file cancellato. Il numero è l'**inode**. Prova a leggerne il contenuto (usa il numero che vedi tu):

```
 debugfs -R "cat <13>" prova.img
 debugfs -R "stat <13>" prova.img
```

Se il contenuto è ancora presente lo vedi a schermo (nel mondo reale non è garantito: dipende da cosa è stato scritto dopo). Il comando `stat` mostra le date, compreso il momento di cancellazione (`dtime`). Poi cerca il testo direttamente nell'immagine, ignorando il file system:

```
 strings -a prova.img | grep -i riservato
```

Annota: in quali modi hai ritrovato il file? Cosa ti dice il `dtime`? Perché il file è ancora presente dopo la cancellazione, e cosa dovresti fare per renderlo irrecuperabile?

Nota: i comandi e i risultati possono variare leggermente con la versione di `debugfs`; se un comando non va, annota l'errore e continua con gli altri.

**Passo successivo facoltativo:** installa Sleuth Kit (`sudo apt install sleuthkit`) e prova `fls -r prova.img` e `fls -rd prova.img` (solo voci cancellate), poi `icat prova.img 13`. Se hai Windows, scarica Autopsy dal sito ufficiale e crea un caso su una piccola immagine di prova.

## Verifica del capitolo

1. Cosa succede ai dati quando si cancella un file?
2. Cosa sono i MAC times e perché vanno interpretati con cautela?
3. A cosa servono Autopsy e Sleuth Kit?
4. Cos'è un inode?
5. Come si rende un dato davvero irrecuperabile?

# Capitolo 6: Analisi della memoria

## Obiettivo del capitolo

Alla fine di questo capitolo saprai perché la memoria è una prova preziosa, cosa si può trovare in un'immagine di memoria e come si inizia con Volatility 3 su campioni di addestramento.

## 6.1 Perché la memoria

La **RAM** contiene ciò che il sistema sta facendo adesso: processi, connessioni, comandi digitati, chiavi di cifratura, moduli caricati. Spesso conserva tracce di attività che **non lasciano nulla sul disco**, e sparisce allo spegnimento. Per questo si acquisisce **prima** di spegnere (ordine di volatilità).

## 6.2 Cosa si cerca

- **processi** in esecuzione e la loro struttura padre-figlio (come nel Libro 10, capitolo 3);
- **riga di comando** con cui sono stati avviati;
- **connessioni di rete** aperte;
- **moduli e librerie** caricati e **codice inserito** in altri processi;
- **utenti** e sessioni;
- **stringhe** in memoria (indirizzi, comandi, testi).

## 6.3 Volatility 3

**Volatility 3** è il framework gratuito più usato per l'analisi della memoria, con plugin per Windows, Linux e macOS. Si installa con il gestore di pacchetti di Python, ad esempio:

```
 python3 -m venv ~/vol
 source ~/vol/bin/activate
 pip install volatility3
 vol -h
```

Il nome del comando e le opzioni possono variare con la versione: consulta la **documentazione ufficiale**. L'uso tipico è `vol -f immagine.raw` seguito da un plugin, come `windows.info` (informazioni sul sistema), `windows.pslist` e `windows.pstree` (processi), `windows.cmdline` (righe di comando), `windows.netscan` (connessioni).

## 6.4 Dove trovare memorie di prova

Non devi acquisire memorie da sistemi infetti per imparare: esistono **immagini di memoria di addestramento** pubblicate per scopi didattici, per esempio quelle delle piattaforme **CyberDefenders** e **Blue Team Labs**, i laboratori **MemLabs** e le raccolte di campioni della comunità di Volatility. Leggi sempre le **istruzioni e le condizioni d'uso**. Il file può essere grande (alcuni GB): controlla lo spazio nella VM.

Nota di cautela: anche se si tratta di una memoria e non di un programma, può contenere resti di malware. Lavora nella **VM di laboratorio isolata** (Libro 8, capitolo 2), con snapshot, e **non eseguire** nulla che trovi dentro.

## 6.5 Esercizio pratico

**Parte 1: installazione.** Nella VM di laboratorio, crea l'ambiente e installa Volatility 3 come sopra. Esegui `vol -h` e leggi l'elenco dei plugin. Annota cinque plugin che ti sembrano utili e perché.

**Parte 2: un caso guidato.** Scegli **una stanza o un laboratorio guidato** su memoria (CyberDefenders, Blue Team Labs o simili) con spiegazioni passo passo e segui la guida. Annota per ogni domanda: plugin usato, comando, risultato e come lo useresti in un rapporto.

**Parte 3: il ragionamento.** Rispondi per iscritto: perché un processo `powershell.exe` figlio di un programma di Office è un segnale da approfondire? Quali altri campi ti servono per decidere se è davvero malevolo?

## Verifica del capitolo

1. Perché la memoria è una prova preziosa?
2. Cosa si può trovare in un'immagine di memoria?
3. A cosa serve Volatility?
4. Dove si trovano immagini di memoria di addestramento?
5. Quali precauzioni valgono quando si analizza una memoria che può contenere malware?

# Capitolo 7: Artefatti di Windows e Linux

## Obiettivo del capitolo

Alla fine di questo capitolo conoscerai gli artefatti (tracce lasciate dal sistema) più utili in un'indagine e dove cercarli.

## 7.1 Gli artefatti

Un **artefatto** è una traccia lasciata dall'uso normale del sistema: un registro, una cache, un file temporaneo. Non nasce per fare sicurezza, ma racconta cosa è successo.

## 7.2 Artefatti di Windows

- **Registri eventi**: accessi, processi, servizi, PowerShell, Sysmon (Libro 10).
- **Registro di sistema**: programmi eseguiti di recente, dispositivi USB, avvio automatico.
- **Prefetch**: file che mostrano quali programmi sono stati eseguiti e quante volte.
- **File recenti, elenchi di salto** (*jump lists*) e collegamenti: documenti aperti.
- **Cestino**: file cancellati dall'utente.
- **Cronologia del browser**: siti visitati, download.
- **$MFT** e **registri del file system**: cronologia dei file sul disco.
- **Attività pianificate** e **servizi**: persistenza.
- **Copie shadow** (punti di ripristino): versioni precedenti dei file.

Gli strumenti gratuiti di **Eric Zimmerman** (per esempio per Prefetch, registro e MFT) sono molto usati, e **Autopsy** ne integra molte funzioni.

## 7.3 Artefatti di Linux

- **/var/log**: `auth.log` (o `secure`), `syslog`, log dei servizi (Libro 7, capitolo 2);
- `last`**,**`lastb`**,**`wtmp`: accessi riusciti e falliti;
- **cronologia della shell** (`~/.bash_history`): comandi digitati (può essere cancellata o disattivata);
- **attività pianificate** (`crontab`) e **servizi** (`systemd`): persistenza;
- **chiavi SSH** in `~/.ssh/authorized_keys`: accessi autorizzati;
- **file modificati di recente** e **permessi insoliti**;
- **pacchetti installati** (`dpkg.log`).

## 7.4 Interpretare con attenzione

Un artefatto da solo non prova nulla. Un file di Prefetch dice che un programma è stato eseguito, non **chi** lo ha avviato né **perché**. L'indagine consiste nel **correlare** più artefatti (capitolo 8) e nel distinguere la normalità dall'anomalia. Inoltre un avversario può cancellare o alterare gli artefatti, quindi anche la **loro assenza** può essere un indizio (come il registro cancellato, evento 1102).

## 7.5 Esercizio pratico

**Su Linux** (WSL2 o VM). Esamina i tuoi artefatti:

```
 last -n 10
 tail -n 20 ~/.bash_history
 crontab -l
 ls -la ~/.ssh
 find ~ -mtime -1 -type f | head
```

Alcuni comandi possono dare errori o output vuoto (per esempio se non hai `crontab` o la cartella `.ssh`): annota cosa trovi. Rispondi: quali informazioni ti darebbero indizi su un accesso non autorizzato?

**Su Windows** (solo osservazione, come amministratore se richiesto). Apri Esplora risorse e guarda la cartella dei file recenti (digita `shell:recent` nella barra degli indirizzi). Apri il Visualizzatore eventi e cerca eventi del servizio *Programma di avvio* oppure ripeti una ricerca del Libro 10, capitolo 4. Annota tre artefatti che trovi e cosa raccontano della tua attività della settimana.

**Riflessione:** in un'indagine, quali artefatti guarderesti per rispondere a "questo utente ha aperto un documento e poi è successo qualcosa?".

## Verifica del capitolo

1. Cos'è un artefatto?
2. Quali artefatti di Windows mostrano programmi eseguiti di recente?
3. Cosa dice un file di cronologia della shell e cosa non dice?
4. Perché la mancanza di un artefatto può essere un indizio?
5. Perché si correlano più artefatti?

# Capitolo 8: Timeline e correlazione

## Obiettivo del capitolo

Alla fine di questo capitolo saprai mettere insieme eventi di fonti diverse in una timeline unica e usarla per raccontare la sequenza di un incidente.

## 8.1 Perché la timeline

Ogni fonte racconta un pezzo: l'accesso VPN, un evento sull'endpoint, un accesso a un file server. Da sole sembrano innocue; **messe in fila** raccontano una storia. La timeline è lo strumento principale per ricostruire un incidente e per scrivere il rapporto.

## 8.2 Come si costruisce

1. **Raccogli** gli eventi da più fonti.
2. **Normalizza il tempo**: tutto in **UTC**, con lo stesso formato. Controlla le differenze di orologio tra i sistemi (Libro 7, capitolo 2).
3. **Unisci** e **ordina** per tempo.
4. **Annota** la fonte di ogni riga.
5. **Filtra** il rumore e **segna gli eventi chiave**.
6. **Cerca i buchi**: periodi senza dati, fonti mancanti.
7. **Formula ipotesi** e cerca **prove a favore e contro**.

Strumenti gratuiti professionali: **Plaso (log2timeline)** per creare timeline da molti artefatti e **Timesketch** per analizzarle in gruppo. Per capire il principio basta un foglio di calcolo o un piccolo programma.

## 8.3 Un esempio di storia

Immagina questi frammenti da tre fonti: VPN (accessi falliti e poi riusciti da un indirizzo esterno), endpoint (un programma Office che avvia una console, poi una connessione verso l'esterno, poi un nuovo servizio) e file server (accesso di rete dallo stesso utente, molti file letti, registro cancellato). Messi in ordine, raccontano un percorso: accesso, esecuzione, persistenza, movimento, raccolta dei dati, cancellazione delle tracce. Per ciascun passo puoi indicare la **tecnica ATT&CK** corrispondente.

## 8.4 Distinguere fatti e ipotesi

Nella timeline scrivi i **fatti osservati**; nelle note scrivi le **ipotesi** (con livello di confidenza). Per esempio: fatto = "alle 10:03 accesso VPN riuscito dall'indirizzo X dopo due fallimenti"; ipotesi = "le credenziali sono state indovinate o rubate" (confidenza media, da verificare).

## 8.5 Esercizio pratico

Crea tre file CSV con eventi **inventati** (indirizzo `203.0.113.50`, riservato alla documentazione). `fonte_auth.csv`:

```
 ora,descrizione
 2026-11-26 10:02:10,VPN: accesso fallito utente=paola ip=203.0.113.50
 2026-11-26 10:02:40,VPN: accesso fallito utente=paola ip=203.0.113.50
 2026-11-26 10:03:15,VPN: accesso riuscito utente=paola ip=203.0.113.50
 2026-11-26 10:41:00,VPN: disconnessione utente=paola
```

`fonte_endpoint.csv`:

```
 ora,descrizione
 2026-11-26 10:05:30,PC-VENDITE-02: powershell.exe avviato da winword.exe
 2026-11-26 10:06:02,PC-VENDITE-02: connessione verso 203.0.113.50:443
 2026-11-26 10:12:44,PC-VENDITE-02: nuovo servizio NomeStrano
```

`fonte_server.csv`:

```
 ora,descrizione
 2026-11-26 10:15:20,SRV-FILE-01: accesso di rete utente=paola
 2026-11-26 10:16:05,SRV-FILE-01: lettura di 340 file in Contratti
 2026-11-26 10:20:11,SRV-FILE-01: cancellazione registro Sicurezza (1102)
```

Poi crea `timeline.py`:

```
 import csv
```

```
 fonti = ["fonte_auth.csv", "fonte_endpoint.csv", "fonte_server.csv"]
 eventi = []
```

```
 for nome in fonti:
     etichetta = nome.replace("fonte_", "").replace(".csv", "")
     with open(nome) as f:
         for r in csv.DictReader(f):
             eventi.append((r["ora"], etichetta, r["descrizione"]))
```

```
 eventi.sort()
 for ora, fonte, testo in eventi:
     print("%s | %-9s | %s" % (ora, fonte, testo))
```

Eseguilo con `python3 timeline.py`: otterrai dieci righe in ordine di tempo con la fonte. Poi nel quaderno:

1. dividi la sequenza in **fasi** (accesso, esecuzione, persistenza, movimento, raccolta, cancellazione delle tracce) e indica per ciascuna una tecnica ATT&CK;
2. scrivi tre **fatti** e tre **ipotesi** con la confidenza;
3. indica **cosa ti manca** per essere più sicuro (quali altri log chiederesti?);
4. scrivi le prime tre **azioni di contenimento** che proporresti e in che ordine.

## Verifica del capitolo

1. Perché una timeline è così utile?
2. Perché si normalizza il tempo in UTC?
3. Qual è la differenza tra fatto e ipotesi?
4. Cosa sono Plaso e Timesketch?
5. Perché si cercano i buchi nella timeline?

# Capitolo 9: Il rapporto d'incidente e la

**comunicazione**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai scrivere un rapporto d'incidente per pubblici diversi e saprai quali obblighi di comunicazione possono scattare.

## 9.1 Per chi scrivi

- **la direzione**: cosa è successo, impatto, rischi, decisioni da prendere;
- **i tecnici**: cronologia, indicatori, cause, correzioni;
- **legale e conformità**: dati coinvolti, tempi, notifiche;
- **i clienti e il pubblico**, se serve: cosa è successo, cosa fare, cosa stiamo facendo.

Il rapporto tecnico e la comunicazione esterna sono documenti **diversi**.

## 9.2 La struttura del rapporto

1. **Sintesi per la direzione** (una pagina).
2. **Cronologia** dell'incidente e della risposta.
3. **Causa e vettore di ingresso** (per quanto noti).
4. **Sistemi e dati coinvolti**.
5. **Impatto** (servizi, dati, costi, persone).
6. **Azioni di contenimento, eliminazione e ripristino**.
7. **Indicatori di compromissione** (Libro 8, capitolo 5).
8. **Cosa ha funzionato e cosa no**.
9. **Raccomandazioni** con priorità e responsabili.
10. **Allegati** (timeline, prove, registro di custodia).

## 9.3 Scrivere bene

- **fatti separati dalle ipotesi**, con la confidenza;
- niente **colpe**: si descrivono processi e sistemi, non si cercano capri espiatori;
- **date e ore in UTC** e con fuso orario esplicito;
- frasi **brevi e concrete**;
- rimuovi dati personali e credenziali dagli allegati;
- classifica il documento (per esempio con il TLP del Libro 8) e limita la distribuzione.

## 9.4 Obblighi di comunicazione

Possono scattare obblighi di legge. Come orientamento generale (da verificare con il responsabile legale):

- in caso di **violazione di dati personali** il **GDPR** richiede, quando ne ricorrono le condizioni, la notifica all'autorità (in Italia il Garante) **senza ingiustificato ritardo e, ove possibile, entro 72 ore** dalla scoperta, e in alcuni casi anche la comunicazione agli interessati;
- le organizzazioni soggette alla **NIS2** hanno ulteriori obblighi di segnalazione di incidenti significativi, con tempi stringenti;
- contratti con clienti e assicurazioni possono prevedere avvisi.

Non è consulenza legale: servono le persone competenti, e vanno coinvolte **presto**.

## 9.5 Le lezioni apprese

Una riunione senza colpe, entro pochi giorni dalla chiusura, con tre domande: **cosa è successo**, **come l'abbiamo gestito**, **cosa cambiamo**. Ogni azione ha un **responsabile** e una **scadenza**, altrimenti resta un elenco di buone intenzioni.

## 9.6 Esercizio pratico

Riprendi la timeline del capitolo 8 e scrivi il **rapporto d'incidente** di una pagina e mezza in `rapporto_incidente.md`, con le sezioni 1-9 del paragrafo 9.2 (usa dati inventati dove mancano). Poi:

1. scrivi separatamente una **comunicazione di cinque righe** per i dipendenti dell'azienda immaginaria, chiara e non allarmistica;
2. indica **quali obblighi di notifica** potrebbero scattare, dato che sono stati letti 340 file in una cartella "Contratti", e **chi devi coinvolgere** subito;
3. scrivi **cinque raccomandazioni** con responsabile e scadenza.

Rileggi come se fossi un dirigente non tecnico: capisci cosa è successo e cosa devi decidere?

## Verifica del capitolo

1. Perché si scrivono documenti diversi per pubblici diversi?
2. Cosa contiene un rapporto d'incidente?
3. Cosa prevede il GDPR in caso di violazione di dati personali?
4. Perché si evitano le colpe nelle lezioni apprese?
5. Perché ogni raccomandazione ha un responsabile e una scadenza?

# Capitolo 10: Esercitazione completa

## Obiettivo del capitolo

Alla fine di questo capitolo avrai svolto un'intera esercitazione di risposta a un incidente, dall'avviso al rapporto, usando tutto ciò che hai imparato nel libro.

## 10.1 Lo scenario

Una piccola azienda di vendite ha un VPN, i computer dei dipendenti, un server di file e un SOC esterno (tu). Alle 10:03 UTC il SIEM segnala un accesso VPN riuscito dell'utente `paola` dopo due tentativi falliti, da un indirizzo esterno mai visto (`203.0.113.50`). Le fonti di log sono quelle del capitolo 8.

## 10.2 I passi

1. **Triage**: classifica l'avviso (Libro 11, capitolo 8). Indica cosa guardi per prima cosa e perché.
2. **Apri la cronologia** e scrivi le prime righe in tempo reale.
3. **Scoping**: sistemi e account coinvolti, finestra temporale.
4. **Contenimento**: scegli e giustifica le azioni (disattivare la sessione VPN e reimpostare le credenziali di `paola`, isolare il PC, controllare gli altri accessi del server file), in ordine.
5. **Acquisizione**: elenca cosa raccoglieresti e in quale ordine (informazioni volatili del PC, memoria, log del server e del VPN, immagine del disco se necessario) e come garantisci la catena di custodia.
6. **Analisi**: usa la timeline per ricostruire le fasi e le tecniche ATT&CK; elenca cosa ti manca.
7. **Eliminazione e ripristino**: cosa rimuovi (il servizio sospetto, accessi), cosa correggi (MFA sul VPN, regole su Office e PowerShell, segmentazione), come verifichi che l'avversario non sia ancora presente.
8. **Notifiche**: valuta con il responsabile legale (dati dei contratti letti).
9. **Rapporto** e **lezioni apprese**.

## 10.3 Il fascicolo finale

Metti insieme in una cartella `esercitazione_incidente`: cronologia, scheda d'incidente, scheda di triage, catena di custodia, timeline, rapporto, comunicazione ai dipendenti, elenco di raccomandazioni con responsabili e scadenze. È un ottimo elemento del portfolio difensivo, se ripulito da dati reali.

## 10.4 Esercizio pratico

Completa l'esercitazione per iscritto. Dedica un tempo definito (per esempio due sessioni da un'ora) e, per la seconda, **cambia ruolo**: immagina di essere il dirigente che legge il rapporto e annota le domande che farebbe. Rispondi poi:

1. quale fase hai trovato più difficile?
2. quale informazione ti ha fatto cambiare idea durante l'analisi?
3. quale azione preventiva avrebbe evitato o limitato l'incidente?
4. cosa studieresti ancora?

## Verifica del capitolo

1. Quali sono i passi principali dell'esercitazione?
2. Perché si scrive la cronologia in tempo reale?
3. Perché il contenimento va giustificato?
4. Come verifichi che l'avversario non sia ancora presente?
5. Cosa contiene il fascicolo finale?

## Conclusione del Libro 12

Hai percorso l'intero ciclo di un incidente: preparazione, triage, contenimento, acquisizione delle prove, analisi del file system e della memoria, artefatti, timeline, rapporto e comunicazione. Hai anche provato un'acquisizione e un recupero di file cancellati su un'immagine tua, e costruito una timeline da più fonti.

Il passo successivo è il Libro 13, **Carriera SOC**: come presentarti, preparare il CV con i laboratori che hai fatto, affrontare i colloqui, scegliere le certificazioni e continuare a crescere.
