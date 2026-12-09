# Capitolo 1: Windows per chi difende

## Obiettivo del capitolo

Alla fine di questo capitolo saprai descrivere i pezzi principali di Windows che un analista SOC deve conoscere (processi, servizi, registro, utenti) e perché la maggior parte delle indagini aziendali avviene su sistemi Windows.

## 1.1 Perché Windows

Nelle aziende, la maggior parte delle postazioni e molti server usano Windows, e gli utenti sono quasi sempre gestiti da **Active Directory** (capitolo 6). Per questo molti attacchi reali passano da lì, e per questo un analista SOC junior passa gran parte del tempo a leggere eventi Windows. Questo libro ti dà il vocabolario e gli strumenti per farlo, dal punto di vista di chi **difende**.

## 1.2 I pezzi che contano

- **Processi**: i programmi in esecuzione. Ogni processo ha un **identificativo** (PID), un **processo padre** e un **utente** con cui gira. Chi ha avviato cosa è spesso la domanda centrale di un'indagine.
- **Servizi**: programmi che partono con il sistema e girano in background (come i *daemon* di Linux, Libro 2). Un servizio nuovo e sconosciuto è un segnale da controllare.
- **Attività pianificate** (*Scheduled Tasks*): azioni che partono a orari o a eventi stabiliti.
- **Registro di sistema** (*Registry*): database di impostazioni. Alcune chiavi contengono i programmi da avviare all'accensione.
- **File system NTFS**: permessi dettagliati su file e cartelle.
- **Utenti, gruppi e privilegi** (capitolo 2).
- **Registri degli eventi** (*Event Log*): la memoria del sistema (capitolo 4).
- **PowerShell**: shell e linguaggio di scripting, usato sia dagli amministratori sia, purtroppo, dagli avversari, perché è già presente e potente.

## 1.3 Persistenza: dove cercare

Ricordi dal Libro 8 che il malware vuole **sopravvivere al riavvio**. I punti classici in cui un amministratore (o un analista) controlla cosa parte automaticamente sono:

- le cartelle **Esecuzione automatica** dell'utente e di sistema;
- le chiavi del registro **Run** e **RunOnce**;
- i **servizi** configurati per l'avvio automatico;
- le **attività pianificate**;
- le **cartelle di avvio** di applicazioni note.

Non è un elenco di cose cattive: sono i posti dove **tutti i programmi legittimi** si registrano. L'analisi consiste nel conoscere la normalità per accorgersi di ciò che non lo è.

## 1.4 Strumenti gratuiti per osservare

- **Visualizzatore eventi** e **PowerShell**: già presenti in Windows.
- **Sysinternals** (di Microsoft): **Process Explorer**, **Process Monitor**, **Autoruns** (mostra tutto ciò che parte automaticamente) e **Sysmon** (capitolo 5).
- **Windows Defender** e il **Centro sicurezza**.

## 1.5 Esercizio pratico

Lavora sul **tuo** computer Windows, senza modificare nulla. Apri PowerShell (cerca "PowerShell" nel menu Start) ed esegui:

```
 Get-Process | Sort-Object CPU -Descending |
   Select-Object -First 10 Name, Id, CPU
 Get-Service | Where-Object { $_.Status -eq 'Running' } |
   Select-Object -First 15 Name, DisplayName
```

Nota: il carattere `|` collega i comandi e il `|` a fine riga permette di continuare sulla riga successiva. Annota nel quaderno:

1. i tre processi che usano più CPU e a cosa servono (cerca il nome se non lo conosci);
2. cinque servizi in esecuzione e cosa fanno;
3. cosa è un PID e perché è utile in un'indagine.

Scarica poi **Autoruns** dalla pagina ufficiale di Microsoft Sysinternals, aprilo (come amministratore) e guarda la scheda **Logon**: quali programmi partono con il tuo accesso? Ne riconosci tutti? **Non cancellare né disabilitare nulla**: l'esercizio è solo osservare.

## Verifica del capitolo

1. Perché un analista SOC deve conoscere bene Windows?
2. Cosa sono un processo e un servizio, e qual è la differenza?
3. Cos'è la persistenza e dove si controlla?
4. A cosa serve Autoruns?
5. Perché PowerShell è importante sia per gli amministratori sia per gli avversari?

# Capitolo 2: Utenti, gruppi e privilegi

## Obiettivo del capitolo

Alla fine di questo capitolo saprai come Windows gestisce utenti, gruppi e privilegi, cosa significa UAC e perché gli account con privilegi elevati sono il bersaglio principale.

## 2.1 Utenti e gruppi

Un **utente** è un'identità (persona o servizio). Un **gruppo** raccoglie utenti per assegnare permessi in blocco. Ogni utente e gruppo ha un identificativo univoco chiamato **SID** (*Security* *Identifier*). Gruppi importanti sul computer locale:

- **Administrators**: controllo totale del sistema;
- **Users**: utenti normali;
- **Remote Desktop Users**: possono collegarsi da remoto;
- **Backup Operators**: possono leggere file per il backup, a volte aggirando i permessi.

Nel dominio (capitolo 6) esistono anche **Domain Admins** e **Enterprise Admins**, i gruppi più potenti dell'organizzazione.

## 2.2 Account locali e account di dominio

- **Account locale**: esiste solo sul computer.
- **Account di dominio**: gestito centralmente da Active Directory, valido su molti computer.
- **Account di servizio**: usato da un programma o da un servizio, non da una persona. Spesso ha password mai cambiate e permessi eccessivi, quindi è un punto debole classico.

## 2.3 UAC e privilegi

Il **Controllo dell'account utente** (UAC) è la finestra che chiede conferma quando un programma vuole privilegi elevati. Anche un amministratore lavora di solito con un "token" ridotto, e **eleva** solo quando serve. Esistono poi **privilegi** specifici (per esempio "eseguire il debug di programmi"), assegnabili anche senza essere amministratore, e alcuni sono sensibili.

## 2.4 Il principio del privilegio minimo

Applicato a Windows (Libro 3):

- gli utenti lavorano con **account normali**;
- gli amministratori usano un **account separato** solo per attività amministrative;
- gli **account di servizio** hanno il minimo necessario;
- l'appartenenza ai gruppi potenti è **ridotta e verificata periodicamente**.

## 2.5 Perché i privilegi interessano ai SOC

Quando un avversario ottiene l'accesso, il suo obiettivo tipico è **salire di privilegi**. Per questo conta molto rilevare: nuovi account creati (evento 4720), account aggiunti a gruppi privilegiati (4728, 4732, 4756), accessi con privilegi speciali (4672), tentativi di reimpostare password altrui (4724). Impari questi eventi nel capitolo 4.

## 2.6 Esercizio pratico

Nel tuo PowerShell (alcune informazioni richiedono di aprirlo come amministratore):

```
 whoami
 whoami /groups
 Get-LocalUser | Select-Object Name, Enabled, LastLogon
 Get-LocalGroupMember -Group "Administrators"
```

Annota:

1. con quale utente stai lavorando e in quali gruppi sei;
2. quanti account locali esistono e quali sono attivi;
3. chi fa parte del gruppo Administrators: ti aspettavi proprio quelle persone?

Poi rifletti: nella tua situazione domestica, usi un account amministratore per l'uso quotidiano? Cosa cambierebbe lavorando con un account normale e un amministratore separato?

**Non creare né modificare account di sistema in questo esercizio.**

## Verifica del capitolo

1. Qual è la differenza tra account locale, di dominio e di servizio?
2. Cos'è un SID?
3. Cosa fa l'UAC?
4. Perché gli account di servizio sono un punto debole classico?
5. Quali eventi segnalano l'aggiunta di un utente a un gruppo privilegiato?

# Capitolo 3: Osservare processi, servizi e

**rete**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai ispezionare i processi, i servizi, le attività pianificate e le connessioni di rete di un sistema Windows con PowerShell, per capire cosa sta succedendo su una macchina.

## 3.1 Cosa chiedere a un sistema

Quando un analista deve capire se una macchina è sospetta, pone domande ordinate:

1. quali **processi** girano, chi li ha avviati e da dove?
2. quali **servizi** e **attività pianificate** sono presenti?
3. cosa parte **all'avvio**?
4. con chi sta **comunicando** il sistema?
5. cosa è **cambiato** di recente?

Le risposte non dicono da sole se c'è un problema, ma indicano dove guardare.

## 3.2 Processi e relazioni padre-figlio

Ogni processo ha un **padre**. Alcune catene sono normali (un browser che avvia processi figli) e altre insolite (un programma di Office che avvia una console di comandi). Il Libro 7 lo ha accennato: conta il **contesto**.

## 3.3 Rete

Le connessioni attive mostrano con quali indirizzi e porte comunica ogni processo. Collegandole al **PID** capisci **quale programma** apre ogni connessione.

## 3.4 Esercizio pratico

In PowerShell, sul **tuo** computer:

```
 Get-NetTCPConnection -State Established |
   Select-Object LocalPort, RemoteAddress, RemotePort, OwningProcess |
   Select-Object -First 15
```

Prendi un valore della colonna `OwningProcess` e scopri a quale programma appartiene:

```
 Get-Process -Id 1234
```

(sostituisci `1234` con il PID che hai trovato). Poi esamina avvio automatico e attività pianificate:

```
 Get-ItemProperty `
   'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run'
 Get-ScheduledTask |
   Where-Object { $_.State -ne 'Disabled' } |
   Select-Object -First 15 TaskName, TaskPath, State
```

L'accento grave (il carattere a sinistra del numero 1 nella tastiera americana, ottenibile in Windows con Alt+96) messo a fine riga serve a continuare un comando sulla riga dopo.

Rispondi nel quaderno:

1. quali tre programmi hanno connessioni attive e con quali indirizzi parlano? (cerca su un sito di reputazione solo gli indirizzi che non riconosci);
2. cosa trovi nella chiave `Run` del tuo utente? ti aspettavi quei programmi?
3. quante attività pianificate ci sono e quali ti sembrano di sistema, di Microsoft o di terze parti?

Il capitolo si conclude con una regola: **osserva, annota, non cancellare**. Se qualcosa non riconosci, informati prima di disattivarlo.

## Verifica del capitolo

1. Quali domande poni a un sistema sospetto?
2. Cos'è la relazione padre-figlio tra processi e perché è utile?
3. Come colleghi una connessione di rete a un programma?
4. Dove si trovano i programmi che partono automaticamente per un utente?
5. Perché non si cancella subito ciò che non si riconosce?

# Capitolo 4: Gli eventi di sicurezza di

**Windows**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai leggere gli eventi principali del registro Sicurezza, capire i tipi di accesso e interrogare i log con PowerShell.

## 4.1 Dove sono i log

Il **Visualizzatore eventi** raccoglie i registri. I principali:

- **Sicurezza**: accessi, privilegi, creazione di processi e account (se la verifica è abilitata);
- **Sistema**: servizi, driver, avvio e arresto;
- **Applicazione**: errori delle applicazioni;
- registri specifici sotto *Registri applicazioni e servizi*, per esempio PowerShell e Sysmon (capitolo 5).

Per leggere il registro Sicurezza servono **privilegi di amministratore**.

## 4.2 Gli eventi da conoscere

- **4624**: accesso riuscito.
- **4625**: accesso fallito.
- **4634 / 4647**: disconnessione.
- **4648**: accesso con credenziali esplicite.
- **4672**: assegnati privilegi speciali a un accesso (tipico degli amministratori).
- **4688**: creazione di un processo (richiede abilitazione).
- **4697 / 7045**: installazione di un servizio (Sicurezza / Sistema).
- **4698**: creazione di un'attività pianificata.
- **4720**: creazione di un account utente.
- **4724**: tentativo di reimpostare la password di un account.
- **4728 / 4732 / 4756**: aggiunta di un membro a un gruppo di sicurezza.
- **4740**: blocco di un account.
- **1102**: cancellazione del registro di Sicurezza (evento molto sospetto).

## 4.3 I tipi di accesso (Logon Type)

Negli eventi 4624 e 4625, il campo **Tipo di accesso** dice **come** è avvenuto l'accesso:

- **2**: interattivo (tastiera, sul computer);
- **3**: di rete (per esempio accesso a una cartella condivisa);
- **4**: batch (attività pianificate);
- **5**: servizio;
- **7**: sblocco della sessione;
- **10**: Remote Desktop (RDP);
- **11**: interattivo con credenziali memorizzate in cache.

Un amministratore che accede **dal suo PC** con tipo 2 è normale. Lo stesso amministratore con tipo 10 alle 3 di notte da un indirizzo esterno **merita un controllo**.

## 4.4 Leggere i campi giusti

Di un evento di accesso interessano: **quando**, **quale account** (e dominio), **da quale computer o indirizzo**, **tipo di accesso**, **esito** e, per i fallimenti, il **motivo**. Le domande sono quelle del Libro 7: chi, cosa, quando, dove, con quale esito.

## 4.5 Abilitare la verifica dei processi (facoltativo)

Per vedere gli eventi 4688 con la riga di comando completa bisogna attivare la verifica. Sul **tuo** computer personale, da PowerShell come amministratore:

```
 auditpol /get /category:*
```

Questo mostra le impostazioni attuali (i nomi delle sottocategorie dipendono dalla lingua di Windows). Per attivare la creazione di processi su un sistema in lingua inglese:

```
 auditpol /set /subcategory:"Process Creation" /success:enable
```

Su un sistema in italiano il nome è localizzato: usa quello che vedi nell'elenco. Per includere la riga di comando:

```
 reg add `
  HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System\Audit `
  /v ProcessCreationIncludeCmdLine_Enabled /t REG_DWORD /d 1 /f
```

Gli accenti gravi a fine riga continuano il comando sulla riga successiva: in alternativa scrivilo tutto su una riga. Prima di cambiare le impostazioni, **annota i valori originali**. Gli eventi aumentano di molto il volume del registro Sicurezza: per un esperimento di qualche ora va bene, poi puoi disattivare con `/success:disable` e `/d 0`.

## 4.6 Esercizio pratico

**Parte 1: nel Visualizzatore eventi.** Apri *Registri di Windows*, *Sicurezza*. Filtra (*Filtra registro* *corrente*) per l'ID `4624`, apri tre eventi e annota: account, tipo di accesso e computer di origine. Fai lo stesso con `4672`.

**Parte 2: con PowerShell** (come amministratore):

```
 Get-WinEvent -LogName Security -MaxEvents 10 |
   Select-Object TimeCreated, Id, Message |
   Format-List
 Get-WinEvent -FilterHashtable @{ LogName='Security'; Id=4624 } `
   -MaxEvents 20 |
   Select-Object TimeCreated, Id
```

Se un filtro dice che non ci sono eventi, è normale: significa che non ce ne sono (ad esempio per ID 4625 se non hai mai sbagliato una password).

**Parte 3: provoca un evento innocuo.** Blocca lo schermo con `Win + L`, sbloccalo e cerca nel registro l'evento di sblocco (4624 con tipo 7). Annota data e ora.

**Parte 4: l'attività simulata.** Per esercitarti senza dati reali, usiamo eventi inventati. Crea `genera_eventi.py`:

```
 import csv
 import random
```

```
 random.seed(11)
 utenti = ["mario", "paola", "luca", "anna", "sara", "marco", "elena",
           "admin", "backup", "stampante"]
 righe = []
```

```
 for i in range(120):
     ora = "09:%02d:%02d" % (i // 3, (i * 13) % 60)
     u = random.choice(utenti[:7])
     ip = random.choice(["10.0.0.21", "10.0.0.22", "10.0.0.23"])
     if i % 20 == 0:
         righe.append([ora, 4625, u, ip, 2])
     else:
         righe.append([ora, 4624, u, ip, 2])
```

```
 for k, u in enumerate(utenti):
     for t in range(2):
         ora = "10:%02d:%02d" % (k, t * 20)
         righe.append([ora, 4625, u, "203.0.113.77", 3])
 righe.append(["10:12:05", 4624, "backup", "203.0.113.77", 3])
```

```
 righe.sort()
 with open("eventi.csv", "w", newline="") as f:
     w = csv.writer(f)
     w.writerow(["ora", "id_evento", "utente", "ip", "tipo_accesso"])
     w.writerows(righe)
 print("creato eventi.csv con", len(righe), "eventi")
```

Eseguilo (`python3 genera_eventi.py` in Ubuntu oppure `python genera_eventi.py` in Windows). Poi guarda il file e conta i fallimenti:

```
 head -4 eventi.csv
 grep -c 4625 eventi.csv
```

(In PowerShell: `Get-Content eventi.csv -TotalCount 4` e `(Select-String 4625` `eventi.csv).Count`.)

L'indirizzo `203.0.113.77` è di un intervallo riservato alla documentazione e non esiste. Nel capitolo 8 userai questo file per un rilevatore.

## Verifica del capitolo

1. Cosa indicano gli eventi 4624 e 4625?
2. Cosa significa tipo di accesso 3? E tipo 10?
3. Perché l'evento 1102 è particolarmente sospetto?
4. Quali campi di un evento di accesso sono i più utili?
5. Perché l'attivazione della verifica dei processi va fatta con attenzione?

# Capitolo 5: Sysmon e PowerShell logging

## Obiettivo del capitolo

Alla fine di questo capitolo saprai cos'è Sysmon, quali eventi aggiunge, come si installa in un laboratorio e perché il logging di PowerShell è così prezioso.

## 5.1 Il limite dei log di base

I log di sicurezza standard dicono chi ha fatto l'accesso, ma poco su **cosa ha fatto il sistema dopo**. Mancano dettagli sui processi, sulle connessioni di rete e sui file. **Sysmon** (*System* *Monitor*, di Microsoft Sysinternals) colma questa lacuna con eventi molto dettagliati, registrati nel log *Microsoft-Windows-Sysmon/Operational*.

## 5.2 Eventi Sysmon principali

- **1**: creazione di processo (con riga di comando, hash e processo padre);
- **3**: connessione di rete (processo, indirizzo e porta);
- **7**: caricamento di un modulo (DLL);
- **8**: creazione di un thread remoto in un altro processo;
- **10**: accesso alla memoria di un altro processo;
- **11**: creazione di un file;
- **13**: modifica di un valore del registro;
- **22**: richiesta DNS.

Sysmon si controlla con un file di configurazione XML che dice cosa registrare e cosa escludere. Le configurazioni pubblicate dalla comunità (per esempio quella di SwiftOnSecurity su GitHub) sono un ottimo punto di partenza e riducono il rumore.

## 5.3 PowerShell logging

PowerShell può registrare ciò che esegue:

- **Script Block Logging**: registra il **contenuto** dei blocchi di codice eseguiti, anche se erano codificati o offuscati (evento **4104** nel registro *Microsoft-Windows-PowerShell/Operational*);
- **Module Logging**: registra l'uso dei moduli (evento 4103);
- **Transcription**: salva su file le sessioni.

Per un SOC è uno dei log più utili: mostra **cosa è stato davvero eseguito**. Si abilita con Criteri di gruppo (capitolo 9) o con il registro.

## 5.4 I costi

Più dettaglio significa **più volume**. Serve decidere cosa raccogliere, per quanto tempo conservarlo e come inviarlo a un SIEM. Un'ottima configurazione è quella che il tuo team riesce davvero a **leggere** e a **mantenere**.

## 5.5 Esercizio pratico

**Parte 1: installare Sysmon in una macchina di prova.** Fallo preferibilmente in una **VM Windows di laboratorio** o, se scegli di farlo sul tuo computer, annota come disinstallarlo. Scarica Sysmon dalla pagina ufficiale di Sysinternals e una configurazione pubblica affidabile (cerca "sysmon-config" su GitHub e leggila prima di usarla). Da PowerShell come amministratore, nella cartella di Sysmon:

```
 .\Sysmon64.exe -accepteula -i sysmonconfig.xml
```

(sostituisci il nome del file con quello della configurazione scaricata). Poi apri il Visualizzatore eventi e vai in *Registri applicazioni e servizi*, *Microsoft*, *Windows*, *Sysmon*, *Operational*.

Per disinstallarlo:

```
 .\Sysmon64.exe -u
```

**Parte 2: osservare.** Apri il Blocco note e poi Calcolatrice. Torna in Sysmon e cerca gli eventi con ID `1` (creazione processo). Annota: immagine eseguita, riga di comando, processo padre, hash. Poi apri un sito web e cerca gli eventi `3` (rete) e `22` (DNS).

**Parte 3: rispondi.** Quale evento ti dice che il Blocco note è stato avviato da Esplora risorse? Quali campi useresti per cercare un programma strano avviato da una cartella temporanea?

## Verifica del capitolo

1. Perché i log di sicurezza di base non bastano?
2. Cosa registra l'evento Sysmon 1 e perché è prezioso?
3. A cosa serve lo Script Block Logging di PowerShell?
4. Perché si parte da una configurazione pubblicata?
5. Perché più log non significa sempre meglio?

# Capitolo 6: Active Directory: i concetti

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare cos'è Active Directory, i suoi componenti principali e perché è il centro del controllo degli accessi di molte aziende.

## 6.1 A cosa serve

**Active Directory** (AD) è il servizio di Microsoft che gestisce **identità e accessi** in una rete aziendale: chi sono gli utenti, quali computer esistono, a quali risorse possono accedere. Analogia: l'anagrafe di un comune, con in più il controllo degli ingressi di tutti gli edifici.

## 6.2 I componenti

- **Dominio**: l'unità amministrativa (per esempio `azienda.local`).
- **Controller di dominio** (DC): server che custodisce il database di AD e autentica gli utenti. È il **bene più prezioso** della rete.
- **Foresta** e **alberi**: raggruppamenti di più domini.
- **Unità organizzative** (OU): contenitori per organizzare utenti e computer (per esempio "Vendite", "Server").
- **Utenti, computer e gruppi**: gli oggetti di AD.
- **Criteri di gruppo** (**GPO**, *Group Policy Object*): impostazioni applicate in automatico a utenti e computer (password, firewall, logging, software).
- **DNS**: AD dipende dal DNS per funzionare (Libro 1 e Libro 4).
- **SYSVOL**: cartella condivisa con script e criteri.
- Il **database di AD** (file `NTDS.dit`) contiene gli account e gli hash delle password: per questo i controller di dominio vanno protetti come casseforti.

## 6.3 Perché è un bersaglio

Chi controlla AD controlla praticamente tutta l'azienda: può creare account, vedere le password hash e accedere a quasi ogni sistema. Per questo gli avversari puntano agli **account privilegiati** e ai **controller di dominio**, e per questo il SOC li osserva con particolare attenzione.

## 6.4 Che cosa fa un amministratore di AD

Crea e disattiva account, gestisce gruppi e permessi, distribuisce criteri, segue la politica delle password, gestisce i server. Un analista SOC non ha bisogno di essere un amministratore, ma deve **capire il linguaggio**: quale account ha fatto cosa, in quale gruppo, su quale computer.

## 6.5 Esercizio pratico

Esercizio di studio e disegno, senza strumenti.

1. Disegna un dominio di esempio, `azienda.local`, con: un controller di dominio, due OU ("Vendite" e "Magazzino"), cinque utenti, tre computer e due gruppi ("Vendite-Lettura" e "Amministratori-Server").
2. Segna dove si trova la GPO che impone la lunghezza minima delle password e quella che attiva il logging di PowerShell.
3. Scrivi una frase per ciascuno: cosa succederebbe se un avversario ottenesse (a) un account utente normale, (b) un account di amministratore di dominio.

Poi leggi la panoramica ufficiale di Active Directory nella documentazione di Microsoft Learn e annota tre termini nuovi.

## Verifica del capitolo

1. Cos'è Active Directory e a cosa serve?
2. Cos'è un controller di dominio e perché è così importante?
3. Cosa sono le GPO?
4. Cosa contiene il database di AD?
5. Perché gli account privilegiati sono il bersaglio principale?

# Capitolo 7: Autenticazione in AD: Kerberos

**e NTLM**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai spiegare a grandi linee come funzionano Kerberos e NTLM e quali eventi generano, per riconoscere comportamenti anomali.

## 7.1 Kerberos in parole semplici

**Kerberos** è il protocollo principale di autenticazione in un dominio. Analogia: un parco giochi. All'ingresso mostri un documento e ricevi un **braccialetto** (il TGT, *Ticket Granting Ticket*). Per salire su ogni giostra mostri il braccialetto alla biglietteria, che ti dà un **biglietto per quella giostra** (il TGS, *Ticket Granting Service*). Non devi più mostrare il documento a ogni giostra.

Passi semplificati:

1. l'utente si autentica al controller di dominio (**KDC**) e riceve un **TGT**;
2. per usare un servizio (una cartella condivisa, un database), chiede un **ticket di servizio** presentando il TGT;
3. presenta il ticket al servizio, che lo accetta.

Eventi collegati: **4768** (richiesta TGT), **4769** (richiesta di ticket di servizio), **4771** (preautenticazione fallita).

## 7.2 NTLM

**NTLM** è un protocollo più vecchio, ancora usato quando Kerberos non è disponibile. Non usa i ticket e ha debolezze note, quindi molte organizzazioni cercano di **ridurlo o disattivarlo**. L'evento **4776** registra la validazione di credenziali NTLM.

## 7.3 Account di servizio e SPN

Un servizio che usa Kerberos è identificato da un **SPN** (*Service Principal Name*), associato di solito a un **account di servizio**. Questi account, se hanno password deboli e non cambiano mai, sono tra i punti deboli più frequenti: chi può richiedere i ticket del servizio può provare a ricavare la password **fuori dalla rete**, senza fare rumore. La difesa è usare password lunghe e casuali o **gMSA** (account di servizio gestiti, con password automatica).

## 7.4 Cosa guardare nei log

Una sola richiesta Kerberos non dice nulla. Contano i **modelli**:

- tanti **4771 o 4776 falliti** su account diversi dallo stesso indirizzo;
- un account che richiede **molti ticket di servizio** in poco tempo;
- ticket richiesti con **algoritmi deboli** (cifratura RC4) quando l'ambiente usa solo AES;

- accessi con **tipo 3 e NTLM** da computer che normalmente usano Kerberos;
- account di servizio che accede **in modo interattivo** (tipo 2 o 10), cosa che non dovrebbe mai succedere.

## 7.5 Esercizio pratico

**Parte 1: i tuoi ticket.** Su un computer unito a un dominio (se il tuo non lo è, salta alla parte 2) esegui `klist` in un prompt dei comandi: vedrai i ticket Kerberos dell'utente. Annota quanti sono e per quali servizi.

**Parte 2: disegno.** Su un foglio disegna i passi di Kerberos con i tre attori (utente, controller di dominio, servizio) e scrivi vicino a ogni passo l'evento che compare nel registro del controller di dominio.

**Parte 3: riflessione.** Scrivi tre righe: perché un account di servizio con una password che non cambia da dieci anni è un problema e come lo risolveresti con gMSA.

## Verifica del capitolo

1. Come funziona Kerberos in poche parole?
2. Cosa indicano gli eventi 4768 e 4769?
3. Perché NTLM è considerato debole?
4. Cos'è un account di servizio e perché va protetto?
5. Quali modelli nei log possono segnalare un problema di autenticazione?

# Capitolo 8: Attacchi comuni in AD visti dal

**difensore**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai riconoscere dai log alcune tecniche frequenti contro Active Directory e conoscerai le contromisure principali. Il taglio è **difensivo**: cosa si vede, come si rileva, come si previene.

## 8.1 Come ragiona chi difende

Per ogni tecnica, un analista si chiede quattro cose:

1. **cosa tenta di ottenere** l'avversario?
2. **quali tracce** lascia nei log?
3. **come lo rilevo** con una regola?
4. **come lo prevengo**?

In questo capitolo non si spiega come eseguire gli attacchi, ma come **riconoscerli**.

## 8.2 Password spraying

- **Obiettivo**: ottenere un accesso valido provando **poche password comuni su molti account**, per evitare i blocchi dovuti ai troppi tentativi su un solo account.
- **Tracce**: molti eventi 4625, 4771 o 4776 su **account diversi** dallo stesso indirizzo di origine, in un intervallo breve, spesso con un successo (4624) finale.
- **Rilevamento**: contare gli account distinti falliti per indirizzo o per origine in una finestra di tempo (esercizio più sotto).
- **Prevenzione**: **MFA**, password lunghe, elenchi di password vietate, limiti ai tentativi, blocco degli accessi dall'esterno non necessari.

## 8.3 Uso di credenziali rubate

- **Obiettivo**: usare account validi ottenuti altrove (phishing, violazioni, infostealer, Libro 8).
- **Tracce**: accessi riusciti da posti, orari o dispositivi insoliti; più sessioni contemporanee; accessi dopo una lunga inattività.
- **Rilevamento**: confrontare con il comportamento normale dell'utente; correlazione con eventi di identità del cloud.
- **Prevenzione**: **MFA resistente al phishing**, gestione delle sessioni, formazione, monitoraggio dei dati compromessi.

## 8.4 Ricavare password di account di servizio

- **Obiettivo**: ottenere la password di un account di servizio con password debole.
- **Tracce**: un account utente che richiede **molti ticket di servizio** (evento 4769) per servizi diversi in poco tempo, spesso con cifratura debole.
- **Rilevamento**: soglie e confronto con la normalità; un controllo sugli **account con SPN** e sui loro tipi di cifratura.
- **Prevenzione**: **gMSA** o password lunghe e casuali, cifratura AES, privilegi minimi per gli account di servizio.

## 8.5 Movimento laterale

- **Obiettivo**: spostarsi da un computer all'altro usando credenziali o accessi già ottenuti.
- **Tracce**: accessi di rete (tipo 3) o RDP (tipo 10) da computer che non dovrebbero comunicare tra loro; uso di strumenti di amministrazione remota insoliti; servizi o attività pianificate creati da remoto (7045, 4698).
- **Rilevamento**: mappa dei flussi normali tra postazioni e server; avvisi quando un computer "normale" contatta molti altri.
- **Prevenzione**: **segmentazione**, firewall locali, limitare l'amministrazione remota, **LAPS** (password dell'amministratore locale diversa per ogni computer).

## 8.6 Manipolazione di AD e persistenza

- **Obiettivo**: ottenere o mantenere il controllo, creando account o modificando gruppi e criteri.
- **Tracce**: eventi 4720 (nuovo utente), 4728/4732/4756 (aggiunta a gruppi), **modifiche alle GPO**, richieste di replica verso il controller di dominio da computer che non sono controller, cancellazione dei log (1102).
- **Rilevamento**: avvisi su ogni modifica ai gruppi privilegiati; controllo della **replica** da parte di computer non autorizzati; allarme su 1102.
- **Prevenzione**: pochissimi amministratori, approvazione e registrazione delle modifiche, **modello a livelli** (capitolo 9), monitoraggio dei controller di dominio.

## 8.7 Esercizio pratico

Riprendi `eventi.csv` del capitolo 4 e scrivi un rilevatore di password spraying. Crea `rileva_spray.py`:

```
 import csv
 from collections import defaultdict
```

```
 SOGLIA_UTENTI = 5
 utenti_per_ip = defaultdict(set)
 sospetti = set()
```

```
 with open("eventi.csv") as f:
     for r in csv.DictReader(f):
         ip = r["ip"]
         if r["id_evento"] == "4625":
             utenti_per_ip[ip].add(r["utente"])
             if len(utenti_per_ip[ip]) >= SOGLIA_UTENTI:
                 sospetti.add(ip)
         elif r["id_evento"] == "4624" and ip in sospetti:
             print("ALLARME: accesso riuscito di %s da %s dopo molti "
                   "account provati" % (r["utente"], ip))
```

```
 for ip in sorted(sospetti):
     n = len(utenti_per_ip[ip])
     print("AVVISO: %s ha fallito l'accesso su %d account diversi"
           % (ip, n))
```

Eseguilo: dovresti vedere un allarme per l'account `backup` e un avviso per `203.0.113.77` con 10 account diversi. Poi:

1. cambia `SOGLIA_UTENTI` a 11: cosa succede e cosa significa?
2. riduci la soglia a 2: compaiono falsi positivi? Perché?
3. scrivi la **scheda** della regola: descrizione, tecnica, fonte dei log, soglia, falsi positivi (per esempio uno scanner di vulnerabilità interno autorizzato), azione dell'analista;
4. descrivi in tre righe come estenderesti la regola con una finestra di tempo di dieci minuti.

## Verifica del capitolo

1. Quali quattro domande si pone un difensore per ogni tecnica?
2. Cos'è il password spraying e come si riconosce nei log?
3. Perché un account con SPN e password debole è un rischio?
4. Quali eventi segnalano modifiche ai gruppi privilegiati?
5. Come previene il movimento laterale la segmentazione?

# Capitolo 9: Rafforzare Windows e Active

**Directory**

## Obiettivo del capitolo

Alla fine di questo capitolo conoscerai le misure di hardening più efficaci per postazioni e dominio e saprai come si impostano i criteri di verifica e di logging.

## 9.1 Il modello a livelli

Il **tiering** separa l'amministrazione in livelli per evitare che le credenziali più potenti compaiano su macchine meno sicure:

- **Livello 0**: controller di dominio e account che li amministrano;
- **Livello 1**: server aziendali;
- **Livello 2**: postazioni degli utenti.

Regola: un amministratore di un livello **non accede** a macchine di livello inferiore con le credenziali del suo livello. Così se una postazione viene compromessa, le credenziali di dominio non ci sono.

## 9.2 Misure di base per le postazioni

- sistemi e applicazioni **aggiornati**;
- **BitLocker** attivo (Libro 9);
- **Windows Defender** o EDR attivo, con la protezione da manomissione;
- **regole di riduzione della superficie di attacco** (ASR) di Microsoft Defender, che bloccano comportamenti tipici dei malware (macro che avviano programmi, script offuscati);
- **firewall** locale attivo;
- account utente senza privilegi amministrativi;
- **LAPS** (password dell'amministratore locale unica e a rotazione);
- **Credential Guard** dove disponibile, per proteggere le credenziali in memoria;
- disattivare ciò che non serve (**SMBv1**, protocolli vecchi).

## 9.3 Misure per Active Directory

- **pochissimi** amministratori di dominio, con account dedicati;
- gruppo **Protected Users** per gli account sensibili;
- **MFA** su accessi remoti e amministrativi;
- **gMSA** per gli account di servizio;

- **firma SMB** e ridurre o disattivare **NTLM** dove possibile;
- **patch** regolari dei controller di dominio;
- **backup** del dominio testati e conservati fuori dalla rete;
- verifiche periodiche con strumenti difensivi gratuiti come **PingCastle** o **BloodHound Community Edition**, usati **solo sul proprio dominio autorizzato**, per vedere dove l'organizzazione è debole;
- **eliminare** account vecchi e permessi inutili.

## 9.4 Il logging come misura di sicurezza

Il logging deciso dai **criteri di gruppo** rende l'ambiente osservabile:

- **verifica dei criteri di sicurezza avanzati** (accessi, gestione account, creazione di processi, modifiche ai criteri);
- inclusione della **riga di comando** negli eventi 4688;
- **Script Block Logging** di PowerShell;
- **Sysmon** distribuito con una configurazione controllata;
- **inoltro degli eventi** (*Windows Event Forwarding*) o agenti verso un SIEM (Libro 7);
- **dimensione e conservazione** adeguate dei registri.

## 9.5 Esercizio pratico

**Parte 1: controllo del tuo computer.** In *Sicurezza di Windows* verifica: protezione da virus e minacce attiva, protezione da manomissione attiva, firewall attivo, aggiornamenti recenti, cifratura del dispositivo. Annota lo stato di ciascuna voce.

**Parte 2: checklist.** Prendi la lista dei paragrafi 9.2 e 9.3 e crea nel quaderno una tabella con tre colonne: misura, "la farei in un'azienda piccola?" e priorità (alta, media, bassa). Indica le prime cinque da fare.

**Parte 3: una GPO immaginaria.** Scrivi il testo di una GPO "Logging di sicurezza" con sei impostazioni (per esempio: abilitare creazione di processi con riga di comando, Script Block Logging, dimensione del registro Sicurezza di almeno 1 GB, verifica degli accessi falliti e riusciti, verifica della gestione degli account, installazione di Sysmon). Per ciascuna impostazione scrivi a cosa serve e quale rilevamento rende possibile.

## Verifica del capitolo

1. Cos'è il modello a livelli e quale problema risolve?
2. Cos'è LAPS?
3. Cosa fanno le regole ASR di Microsoft Defender?
4. Quali impostazioni di logging servono a un SOC?

5. Perché strumenti come PingCastle si usano solo sul proprio dominio?

# Capitolo 10: Laboratorio di Active Directory

**e casi d'uso di rilevamento**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai costruire un piccolo laboratorio Active Directory, osservare gli eventi che ne derivano e scrivere casi d'uso di rilevamento per un SOC.

## 10.1 Il laboratorio

Per capire davvero AD serve vederlo funzionare. Un laboratorio minimo, completamente isolato dalla tua rete di casa, richiede:

- **VirtualBox**, che hai già;
- un **controller di dominio** con **Windows Server** in versione di **valutazione gratuita** (dal *Microsoft Evaluation Center*, validità limitata, circa 180 giorni: controlla la pagina ufficiale);
- una **VM client Windows** (anche in valutazione) da unire al dominio;
- **rete interna** tra le due VM, senza connessione a Internet se non serve;
- risorse: indicativamente 4 GB di RAM per il server e 4 GB per il client, adatti a un portatile da 16 GB se le altre applicazioni sono chiuse;
- **snapshot** prima di ogni cambiamento importante.

Le procedure di installazione cambiano con la versione: segui la **documentazione ufficiale Microsoft** ("installare Active Directory Domain Services", "promuovere un server a controller di dominio") e crea un dominio di prova come `lab.local`.

## 10.2 Cosa fare nel laboratorio

1. Crea alcune **OU**, **utenti** e **gruppi** di prova.
2. Unisci la VM client al dominio e accedi con un utente di dominio.
3. Crea una **GPO** che attivi la verifica degli accessi e il logging di PowerShell.
4. Installa Sysmon sul client con la configurazione pubblica e prova a vederne gli eventi.
5. Osserva sul **controller di dominio** gli eventi 4624, 4768, 4769, 4776.
6. **Sbaglia volutamente la password** di un utente di prova più volte e osserva 4625, 4771 e 4740 (blocco dell'account).
7. **Aggiungi un utente di prova a un gruppo** e osserva 4728 o 4732.

Tutto in un ambiente **tuo**, senza collegamento a sistemi reali.

## 10.3 Casi d'uso di rilevamento

Un **caso d'uso** descrive cosa rilevare, con quali dati e cosa fare. Struttura di una scheda:

```
 NOME:
 OBIETTIVO / TECNICA (ATT&CK):
 FONTE DEI LOG E EVENTI:
 LOGICA DI RILEVAMENTO:
 SOGLIE E FINESTRA DI TEMPO:
 FALSI POSITIVI PREVISTI:
 GRAVITA':
 AZIONE DELL'ANALISTA:
```

Esempi di casi d'uso utili per un SOC con Windows:

- password spraying (capitolo 8);
- accesso con account privilegiato da un computer insolito;
- aggiunta di un utente a un gruppo amministrativo;
- cancellazione del registro di Sicurezza;
- nuovo servizio o attività pianificata creati da remoto;
- processo figlio insolito di un programma Office o di un browser;
- esecuzione di PowerShell con contenuto codificato;
- account di servizio con accesso interattivo.

## 10.4 Esercizio pratico

**Parte 1.** Scrivi tre schede di casi d'uso scegliendo dall'elenco, con tutti i campi. Per ciascuna indica un falso positivo realistico e come lo ridurresti.

**Parte 2.** Se hai montato il laboratorio, completa i passi del paragrafo 10.2 e, per ogni evento osservato, annota data, ID, campi principali e il caso d'uso a cui appartiene. Se non lo hai montato ora, pianifica nel quaderno il laboratorio in tre sessioni da un'ora: installazione del server, dominio e utenti, osservazione degli eventi.

**Parte 3.** Riprendi la tabella ATT&CK del Libro 7 e aggiungi una colonna "evento Windows che lo mostra".

## Verifica del capitolo

1. Quali componenti servono per un laboratorio AD minimo?
2. Perché il laboratorio deve essere isolato?
3. Cos'è un caso d'uso di rilevamento e cosa contiene?
4. Quali eventi osservi dopo aver sbagliato più volte la password di un utente?
5. Perché si registrano falsi positivi previsti in ogni scheda?

## Conclusione del Libro 10

Ora conosci i pezzi di Windows che contano per un SOC, gli eventi principali, Sysmon e il logging di PowerShell, i concetti di Active Directory e di Kerberos, le tecniche che i difensori devono saper riconoscere, le misure di rafforzamento e come costruire un laboratorio e casi d'uso di rilevamento. È la parte più vicina al lavoro quotidiano di un analista junior.

Il passo successivo è il Libro 11, **SIEM e rilevamento pratico**: installerai uno strumento (Wazuh o Security Onion), colleghi le fonti di log di questo libro, scrivi regole Sigma e misuri la qualità del rilevamento.
