# Capitolo 1: Il viaggio fin qui

## Obiettivo del capitolo

Alla fine di questo capitolo saprai raccontare in due minuti il percorso che hai fatto, dal primo indirizzo IP fino a un sistema di rilevamento con machine learning.

## 1.1 Da dove sei partito

Sei partito da zero assoluto: non sapevi che cosa fosse un indirizzo IP, né come si apre un terminale. In 17 libri hai costruito, un passo dopo l'altro, un percorso completo. Fermati un momento: è un risultato grande, anche se ogni singola lezione ti è sembrata piccola. Si impara così: **mattone su mattone**, un'ora alla volta.

## 1.2 Il percorso in sei blocchi

1. **Le fondamenta** (Libri 1-4): le reti, Linux, i concetti di sicurezza e l'analisi del traffico. Senza queste non si capisce nulla di ciò che segue.
2. **Attacco e difesa applicativa** (Libri 5-6): come si attaccano e si difendono le applicazioni web; che cos'è un penetration test fatto in modo legale ed etico.
3. **Difesa operativa** (Libri 7, 10, 11, 12): il SOC, i log, Windows e Active Directory, il SIEM, l'indagine e la risposta agli incidenti.
4. **Specializzazioni tecniche** (Libri 8-9): il malware visto dal lato della difesa e la crittografia.
5. **Dati e intelligenza artificiale** (Libri 14-17): Python e statistica, machine learning per il rilevamento, sicurezza dei sistemi di AI e come portare un modello in produzione.
6. **Il lavoro** (Libro 13): il mercato, le certificazioni, il portfolio, il CV, il colloquio.

Il filo degli ultimi quattro libri del quinto blocco è uno solo: **dal dato al sistema**. Nel Libro 14 hai imparato a leggere e misurare i dati; nel 15 hai costruito un modello che rileva; nel 16 hai imparato ad attaccare e difendere quel modello; nel 17 lo hai portato fuori dal notebook, trasformandolo in un **sistema**: dati controllati con uno schema e una quarantena, modello con scheda e impronta, previsioni a lotti, alert leggibili dal SIEM, metriche e soglie, misura della deriva, riaddestramento con confronto e rollback, privacy nei log, scheda del sistema e responsabilità.

In appendice trovi l'indice completo, libro per libro.

## 1.3 Il filo che li unisce

Tre idee tornano in ogni libro, anche quando l'argomento cambia:

- **si agisce solo con autorizzazione**: laboratori tuoi, piattaforme di allenamento, sistemi per cui hai un permesso scritto;
- **si difende a strati**: nessun controllo è perfetto, quindi se ne mettono più, indipendenti;
- **si misura e si documenta**: un'affermazione senza prova vale poco, e un risultato troppo bello va guardato con sospetto.

## 1.4 Come usare questo libro

Questo libro è diverso dagli altri: **non insegna una tecnica nuova**. Serve a fare ordine, valutarti con onestà, scegliere una direzione e avere un piano. Ha un esercizio pratico per capitolo e due piccoli programmi: uno per l'autovalutazione e uno per il diario di studio.

Come sempre: **solo ambienti tuoi o autorizzati**, e nessun dato reale di terzi.

## 1.5 Se ti blocchi

- Ti senti sopraffatto da tutto ciò che c'è da sapere? È normale, e in questo campo lo è per tutti, anche per i professionisti. Nessuno sa tutto: si diventa bravi in poche aree e si riconosce il resto.
- Non ricordi un argomento di un libro vecchio? Riaprilo: i libri servono anche come manuale di consultazione.

## 1.6 Esercizio pratico

1. Prendi un foglio e scrivi i sei blocchi del paragrafo 1.2. Sotto ciascuno annota **una cosa che hai fatto davvero** (un laboratorio, un esercizio, un progetto).
2. Sfoglia l'indice di due libri qualunque e per ciascuno scrivi tre parole chiave che ricordi senza guardare.
3. Racconta a voce, in due minuti, il tuo percorso a una persona non tecnica.
4. Scrivi una frase che comincia con: "All'inizio non sapevo..., adesso so...".

## Verifica del capitolo

1. Quali sono i sei blocchi del percorso?
2. Quali tre idee ritornano in tutti i libri?
3. In quale blocco si colloca il Libro 8?
4. Perché i libri servono anche come manuale di consultazione?
5. Perché nessuno sa tutto in questo campo?

# Capitolo 2: Le competenze, area per area

## Obiettivo del capitolo

Alla fine di questo capitolo saprai descrivere che cosa sai fare in ciascuna area, con le parole di un curriculum e non solo con i titoli dei libri.

## 2.1 Dal "ho letto" al "so fare"

Un titolo di libro non è una competenza. Una competenza si dice con un **verbo** e una **prova**: "so leggere una cattura di rete e riconoscere una scansione di porte (ho analizzato una cattura di prova)". Qui sotto trovi, area per area, ciò che il percorso ti ha fatto praticare. Per ogni area, sul quaderno, aggiungi la **tua prova**: l'esercizio o il progetto che puoi mostrare.

## 2.2 Le aree

**Reti e traffico (Libri 1 e 4).** Indirizzi, porte, DNS, TCP, Wi-Fi; catturare e leggere il traffico con Wireshark, tcpdump e tshark; riconoscere ARP, scansioni, DNS e TLS nelle catture; indagare una cattura.

**Linux e terminale (Libro 2).** Muoversi nel file system, cercare e combinare comandi, permessi, processi, pacchetti, log e script Bash. È la lingua di lavoro di quasi tutti gli strumenti di sicurezza.

**Sicurezza di base (Libro 3).** Gestione del rischio, minacce, phishing, password e autenticazione, crittografia di base, HTTPS, aggiornamenti, hardening, backup e incidenti.

**Sicurezza web (Libro 5).** Come funziona un'applicazione web, le categorie della OWASP Top 10, injection, XSS, sessioni, controllo degli accessi, configurazione, dipendenze, sviluppo sicuro.

**Penetration testing etico (Libro 6).** Ambito, regole d'ingaggio, metodo, raccolta di informazioni, valutazione delle vulnerabilità, rapporto, etica e legge. Fondamentale: **solo con autorizzazione scritta**.

**Difesa, log e SIEM (Libri 7 e 11).** Il lavoro del SOC, analisi dei log, regole di rilevamento e MITRE ATT&CK, Wazuh, Sigma, taratura dei falsi positivi, triage degli avvisi.

**Malware, lato difesa (Libro 8).** Laboratorio sicuro, analisi statica e dinamica, indicatori di compromissione, regole, ransomware e infostealer dal punto di vista di chi difende, rapporto di analisi.

**Crittografia (Libro 9).** Hash, cifratura simmetrica e asimmetrica, firme, certificati e PKI, TLS, gestione di password e segreti.

**Windows e Active Directory (Libro 10).** Utenti e privilegi, eventi di sicurezza, Sysmon, Kerberos e NTLM, attacchi comuni in AD visti dal difensore, hardening.

**Indagine e risposta (Libro 12).** Preparazione, triage, contenimento, acquisizione di prove, file system, memoria, artefatti, timeline, rapporto.

**Python, dati e statistica (Libro 14).** Leggere e trattare dati con pandas, serie temporali, statistica descrittiva, soglie e anomalie, grafici.

**Machine learning per il rilevamento (Libro 15).** Feature, addestramento e test, alberi e foreste, metriche oneste, soglie, anomalie, validazione nel tempo e deriva.

**Sicurezza di ML e LLM (Libro 16).** Iniezione di prompt, difese a strati, avvelenamento ed evasione, catena di fornitura.

**Dal modello al sistema (Libro 17).** Validazione dei dati con schema e quarantena, modello con scheda e impronta, previsioni a lotti, alert per il SIEM con priorità, precisione e richiamo a diverse soglie, deriva (PSI), riaddestramento con confronto su dati mai visti e rollback, privacy nei log, scheda del sistema.

## 2.3 Come trasformarlo in frasi da CV

Una buona frase ha tre parti: **verbo, oggetto, prova**.

- "Ho analizzato catture di rete con Wireshark e tshark, riconoscendo scansioni di porte e anomalie DNS in un laboratorio."
- "Ho scritto regole di rilevamento in formato Sigma e le ho tarate su un laboratorio Wazuh."
- "Ho costruito un rilevatore di accessi anomali con scikit-learn, misurato con precisione e richiamo e verificato nel tempo, su dati sintetici."

Nota l'ultima parte: "su dati sintetici". **Dire dove e come l'hai fatto è un punto di forza**, non una debolezza: dimostra onestà e metodo.

## 2.4 Se ti blocchi

- Non ricordi quale progetto era di quale libro? Guarda l'appendice con l'indice.
- Non hai una prova per un'area? Segnatela: sarà materiale per il piano del capitolo 9.

## 2.5 Esercizio pratico

1. Per ogni area del paragrafo 2.2, scrivi una frase "verbo, oggetto, prova".
2. Scegli le tre frasi di cui sei più orgoglioso e mettile nella bozza del tuo CV (Libro 13).
3. Individua due aree dove la "prova" non esiste ancora.
4. Chiedi a una persona di fiducia di leggere le tue frasi: capisce che cosa sai fare?

## Verifica del capitolo

1. Perché un titolo di libro non è una competenza?
2. Quali sono le tre parti di una buona frase da CV?
3. Perché dichiarare che i dati sono sintetici è un punto di forza?
4. Quale area ti dà la lingua di lavoro di quasi tutti gli strumenti?

5. Che cosa fai se per un'area non hai una prova?

# Capitolo 3: I principi che restano

## Obiettivo del capitolo

Alla fine di questo capitolo saprai enunciare i principi che valgono in tutti i settori della sicurezza e riconoscerli nei libri.

## 3.1 Perché i principi contano più degli strumenti

Gli strumenti cambiano: oggi Wazuh, domani qualcos'altro. I principi restano. Chi li ha capiti si adatta a un nuovo strumento in settimane; chi ha imparato solo i comandi ricomincia da capo a ogni cambiamento. Ecco i principi che hai incontrato, con il punto del percorso dove li hai visti.

## 3.2 I dieci principi

1. **Autorizzazione prima di tutto.** Mai toccare sistemi altrui senza permesso scritto (Libri 3, 5, 6, 16). Non è una formalità: è la differenza tra professione e reato.
2. **Difesa a strati.** Più controlli indipendenti, perché ciascuno può fallire (Libri 3, 5, 16).
3. **Minimo privilegio.** Ognuno ha solo i permessi che gli servono: utenti, programmi, assistenti AI (Libri 2, 10, 16).
4. **Non fidarti dell'input.** Dati, file, richieste, output di un modello: tutto ciò che arriva da fuori si controlla (Libri 5, 16, 17).
5. **Separa dati e comandi.** Quasi tutte le vulnerabilità di tipo "injection" nascono dal mescolare le due cose (Libri 5, 16).
6. **I log sono la memoria.** Senza registri non si indaga e non si rileva (Libri 2, 7, 10, 11, 12).
7. **Misura, non credere.** Precisione e richiamo, falsi positivi, copertura: una difesa si valuta con numeri (Libri 11, 15, 16).
8. **Diffida dei risultati troppo belli.** Un richiamo di 1,00 è quasi sempre un campanello d'allarme (Libri 14, 15, 17).
9. **Documenta e comunica.** Un'analisi che nessuno capisce è un'analisi che non esiste (Libri 6, 8, 12, 13).
10. **Impara dagli incidenti senza cercare colpevoli.** Il processo migliora, la persona non si punisce (Libri 7, 12).

## 3.3 Un esempio che li usa tutti

Immagina che un assistente AI aziendale invii per errore un documento riservato a un indirizzo esterno. Come ragioni?

- **Autorizzazione**: chi ha il permesso di indagare? Si agisce su ciò che è dell'azienda e con incarico.
- **Log**: dove sta la traccia dell'invio? (principio 6).
- **Minimo privilegio**: perché l'assistente poteva inviare fuori? (principio 3).
- **Non fidarti dell'input**: c'era un'istruzione nascosta in un documento letto? (principi 4 e 5).
- **Difesa a strati**: quali strati mancavano? (principio 2).
- **Misura e documenta**: scrivere un rapporto con cronologia e raccomandazioni (principi 7 e 9).
- **Senza colpevoli**: il rapporto spiega il processo, non attacca le persone (principio 10).

## 3.4 Se ti blocchi

- Non riesci a collegare un principio a un caso? Parti da una domanda: "che cosa sarebbe successo senza questo principio?".

## 3.5 Esercizio pratico

1. Per ogni principio, scrivi un esempio **tuo**, preso da un esercizio che hai fatto.
2. Scegli un caso (il phishing a un collega, un server con una porta aperta, una password in chiaro) e applicalo ai dieci principi come nel paragrafo 3.3.
3. Quale principio ti viene più naturale e quale ti costa di più? Perché?
4. Scrivi i dieci principi su un foglio, in parole tue, e tienilo vicino alla scrivania.

## Verifica del capitolo

1. Perché i principi contano più degli strumenti?
2. Che differenza c'è tra una difesa a strati e una sola difesa molto forte?
3. Che cosa significa separare dati e comandi?
4. Perché un risultato troppo bello è sospetto?
5. Che cosa vuol dire imparare dagli incidenti senza cercare colpevoli?

# Capitolo 4: Autovalutazione onesta

## Obiettivo del capitolo

Alla fine di questo capitolo avrai una mappa onesta dei tuoi punti forti e deboli, calcolata con un piccolo programma, e un elenco di che cosa ripassare per primo.

## 4.1 Perché serve

Guardare i propri punti deboli è scomodo, ma è l'unico modo per decidere dove mettere l'ora di studio quotidiana. Senza una mappa si ripassa ciò che già si sa, perché è più piacevole. L'autovalutazione non è un esame e non c'è un voto: è una fotografia di oggi.

La scala:

- **0**: non lo so;
- **1**: lo riconosco, ma non saprei farlo;
- **2**: lo so fare con la guida del libro;
- **3**: lo so fare da solo **e** lo so spiegare.

## 4.2 Il programma

Salva come `autovalutazione.py`. I punteggi nel file sono un **esempio inventato**: tu li sostituirai con i tuoi, dopo aver riflettuto su ciascuna area.

```
 # autovalutazione.py - dove sono forte e dove devo ripassare?
 # Scala: 0 = non lo so, 1 = lo riconosco, 2 = lo so fare con la guida,
 #        3 = lo so fare da solo e lo so spiegare
 AREE = {
     "Reti e traffico": ("Libri 1 e 4", 3),
     "Linux e terminale": ("Libro 2", 3),
     "Sicurezza di base": ("Libro 3", 2),
     "Sicurezza web": ("Libro 5", 2),
     "Penetration test etico": ("Libro 6", 1),
     "Difesa, log e SIEM": ("Libri 7 e 11", 2),
     "Malware (lato difesa)": ("Libro 8", 1),
     "Crittografia": ("Libro 9", 2),
     "Windows e Active Directory": ("Libro 10", 1),
     "Indagine e risposta": ("Libro 12", 1),
     "Python, dati, statistica": ("Libro 14", 3),
     "Machine learning": ("Libro 15", 2),
     "Sicurezza di ML e LLM": ("Libro 16", 1),
     "Dal modello al sistema": ("Libro 17", 1),
 }
```

```
 print("%-28s %-14s livello" % ("area", "dove"))
 for area, (libri, livello) in AREE.items():
     print("%-28s %-14s %s %d" % (area, libri, "#" * livello, livello))
 media = sum(v[1] for v in AREE.values()) / len(AREE)
 print()
 print("media: %.1f su 3" % media)
 minimo = min(v[1] for v in AREE.values())
 deboli = [a for a, v in AREE.items() if v[1] == minimo]
 print("da ripassare per prime (livello %d):" % minimo)
 for a in deboli:
     print("  -", a, "(" + AREE[a][0] + ")")
```

Risultato, con i punteggi di esempio:

```
 area                         dove           livello
 Reti e traffico              Libri 1 e 4    ### 3
 Linux e terminale            Libro 2        ### 3
 Sicurezza di base            Libro 3        ## 2
 Sicurezza web                Libro 5        ## 2
 Penetration test etico       Libro 6        # 1
 Difesa, log e SIEM           Libri 7 e 11   ## 2
 Malware (lato difesa)        Libro 8        # 1
 Crittografia                 Libro 9        ## 2
 Windows e Active Directory   Libro 10       # 1
 Indagine e risposta          Libro 12       # 1
 Python, dati, statistica     Libro 14       ### 3
 Machine learning             Libro 15       ## 2
 Sicurezza di ML e LLM        Libro 16       # 1
 Dal modello al sistema       Libro 17       # 1
```

```
 media: 1.8 su 3
 da ripassare per prime (livello 1):
   - Penetration test etico (Libro 6)
   - Malware (lato difesa) (Libro 8)
   - Windows e Active Directory (Libro 10)
   - Indagine e risposta (Libro 12)
   - Sicurezza di ML e LLM (Libro 16)
   - Dal modello al sistema (Libro 17)
```

Come leggerlo: ogni area ha un livello, il programma calcola la media e mostra le aree più deboli, con il libro da ripassare. Con i punteggi di esempio, le prime aree da ripassare sono sei, tutte al livello 1.

## 4.3 Come essere onesto

- **Il test del "da solo"**: per dare 3 devi riuscire a rifare un esercizio **senza guardare il libro** e a spiegarlo a voce.
- **Il test della spiegazione**: se non sai spiegarlo a un amico, è al massimo 2.
- **Non gonfiare**: un punteggio basso non è una colpa. Serve a scegliere cosa fare, non a giudicarti.
- **Rifallo ogni mese**: vedere i numeri salire è motivante, e se non salgono è un'informazione utile.

## 4.4 Che cosa nessun libro può darti

Anche con tutti i livelli a 3, ti mancherebbero cose che si imparano solo lavorando:

- **la scala reale**: reti con migliaia di dispositivi, log di milioni di righe, dati sporchi;
- **la pressione**: decidere in fretta, con informazioni incomplete;
- **il contesto aziendale**: processi, persone, priorità che cambiano;
- **la varietà**: il mondo reale è meno ordinato dei laboratori.

Dirlo nei colloqui è un punto a favore: mostra consapevolezza. Nel capitolo 9 vedrai come ridurre questa distanza.

## 4.5 Se ti blocchi

- `SyntaxError`: controlla le virgole e le parentesi del dizionario `AREE`.
- Non sai che punteggio dare? Scegli il più basso tra i due che ti sembrano giusti.

## 4.6 Esercizio pratico

1. Salva il programma e sostituisci i punteggi con i tuoi, onestamente.
2. Esegui il programma e annota la media e le aree deboli.
3. Per ciascuna delle prime due aree deboli, scrivi **una azione concreta di 20 minuti** (per esempio "rifare l'esercizio 3 del capitolo 4 del Libro 10").
4. Fissa nel calendario la data del prossimo ricalcolo, tra un mese.

## Verifica del capitolo

1. A che cosa serve un'autovalutazione?
2. Che cosa significa il livello 3 nella scala?
3. Qual è il test della spiegazione?
4. Che cosa non si impara dai libri?
5. Perché conviene rifare l'autovalutazione ogni mese?

# Capitolo 5: Consolidare le conoscenze

## Obiettivo del capitolo

Alla fine di questo capitolo saprai ripassare in modo efficace senza rileggere tutto, e avrai scelto tre progetti da mettere in vetrina.

## 5.1 Ripassare non vuol dire rileggere

Rileggere dà l'illusione di sapere. Funziona meglio **richiamare dalla memoria**: chiudi il libro, prova a spiegare o a rifare, poi controlla. Tre tecniche semplici:

1. **Richiamo attivo**: dopo un capitolo, scrivi su un foglio tutto ciò che ricordi, poi confronta. Ciò che manca è ciò da ripassare.
2. **Ripetizione dilazionata**: rivedi un argomento dopo 1 giorno, 1 settimana, 1 mese. Gli intervalli crescono man mano che lo ricordi meglio.
3. **Rifare, non rileggere**: rilancia un esercizio da zero in una cartella pulita. Se si blocca, hai trovato la lacuna.

## 5.2 Il ripasso a bassa fatica

Per chi fa fatica a mantenere la concentrazione (e il percorso è pensato anche per questo), meglio sessioni brevi e ripetute che lunghe e rare:

- **10 minuti** di richiamo attivo come inizio della sessione quotidiana;
- **una sola cosa per sessione**: un argomento, un esercizio;
- **un compito scritto la sera prima** ("domani: rifare l'esercizio 2 del Libro 4"): al mattino non devi decidere, devi solo partire;
- **inizia in piccolo**: promettiti solo i primi 5 minuti. Spesso, partiti, si continua; se no, hai comunque fatto qualcosa.

## 5.3 Tre progetti da mettere in vetrina

Un portfolio non ha bisogno di dieci progetti: ne bastano **tre buoni**, spiegati bene. Ecco i candidati naturali che già hai costruito:

- **Il rilevatore misurato** (Libri 14-15): dai log ai modelli, con metriche oneste e verifica nel tempo.
- **Il sistema di rilevamento completo** (Libro 17): validazione dei dati, previsioni, alert per il SIEM, misura della deriva e riaddestramento con confronto e rollback, con la scheda del sistema.
- **La revisione di sicurezza di un assistente AI** (Libro 16): attacchi, difese misurate, limiti dichiarati.

Altri candidati: un rapporto di analisi del malware di prova (Libro 8), una timeline di incidente (Libro 12), le regole Sigma del Libro 11.

Per ciascuno serve: un README chiaro, il codice, i limiti scritti, nessun dato reale, nessuna chiave. Se non l'hai ancora fatto, il piano del capitolo 9 prevede il tempo per farlo.

## 5.4 Allenarsi su piattaforme legali

Per fare pratica in un ambiente progettato per questo, esistono piattaforme di addestramento con laboratori e gare (CTF): per esempio TryHackMe, Hack The Box, OverTheWire, picoCTF, e per il lato difensivo CyberDefenders e Blue Team Labs Online. Ricorda: **le offerte gratuite e i prezzi cambiano**, quindi controlla sul sito ufficiale cosa è incluso. Il loro valore è la pratica guidata e la possibilità di scrivere dei **write-up**, cioè resoconti di ciò che hai risolto e di come: sono ottimo materiale per il portfolio (Libro 6).

## 5.5 Se ti blocchi

- Dopo il richiamo attivo ricordi poco? È normale e utile: ti ha mostrato dove stava la lacuna.
- Non sai quale progetto portare avanti? Scegli quello che sai spiegare meglio a voce.

## 5.6 Esercizio pratico

1. Scegli un capitolo di un libro che non riapri da tempo. Chiudi il libro, scrivi tutto ciò che ricordi in 5 minuti, poi confronta.
2. Rifai da zero un esercizio in una cartella pulita. Annota dove ti sei bloccato.
3. Scegli i tuoi tre progetti da vetrina e scrivi per ciascuno la frase di presentazione di una riga.
4. Scrivi in un foglio, per ogni progetto, che cosa manca per renderlo "pubblicabile" (README, limiti, pulizia dei dati).

## Verifica del capitolo

1. Perché rileggere dà un'illusione di sapere?
2. Che cos'è la ripetizione dilazionata?
3. Perché preparare il compito la sera prima aiuta?
4. Quanti progetti bastano per un portfolio e perché?
5. Che cos'è un write-up?

# Capitolo 6: Scegliere la strada

## Obiettivo del capitolo

Alla fine di questo capitolo saprai confrontare i ruoli principali nella sicurezza e sceglierne uno o due su cui puntare nei prossimi mesi.

## 6.1 Non c'è un solo lavoro

La "cybersecurity" non è un mestiere ma un insieme di mestieri molto diversi. Hanno in comune i principi del capitolo 3, ma cambiano giornata tipo, strumenti, orari e stipendio. Qui sotto trovi un quadro **qualitativo**. Per le cifre e per i dettagli sul mercato italiano torna al Libro 13, dove sono indicate con le cautele del caso: variano molto per azienda, città e anzianità, e vanno verificate su fonti aggiornate.

## 6.2 I ruoli principali

**Analista SOC.** Guarda gli avvisi, fa il triage, apre i casi, a volte a turni. È la porta d'ingresso più comune. Usa i Libri 1-4, 7, 10, 11, 12. Pro: molta richiesta, si impara tantissimo. Contro: turni, ritmi intensi, rischio di stanchezza.

**Detection engineer.** Scrive e tara le regole di rilevamento, ragiona su copertura e falsi positivi. Usa i Libri 7, 11, 14, 15. È una crescita naturale dopo il SOC, spesso con orari più regolari.

**Incident responder e DFIR.** Indaga sugli incidenti, raccoglie prove, scrive rapporti. Usa i Libri 8, 10, 12. Richiede nervi saldi e disponibilità in emergenza.

**Sicurezza applicativa (AppSec) e DevSecOps.** Rende sicuro il software: revisione del codice, test, pipeline. Usa i Libri 5, 9, 14, 16, 17. In genere orari d'ufficio e buone prospettive, ma richiede una buona base di programmazione.

**Cloud security.** Mette in sicurezza ambienti cloud. Usa i Libri 1-3, 5, 9, 10. Richiede di studiare i servizi di un fornitore cloud in più.

**Governance, rischio e conformità (GRC).** Politiche, audit, normative (per esempio GDPR e NIS2). Meno tecnico, molto richiesto, adatto anche a consulenze. Usa i Libri 3, 6, 13.

**Penetration tester.** Attacca in modo autorizzato per trovare debolezze. Usa i Libri 5, 6, 9. Richiede molta pratica e un buon portfolio; l'ingresso diretto è più difficile.

**Analista di malware.** Smonta il software malevolo. Usa il Libro 8. Specializzato, richiede pazienza e basi di programmazione.

**Sicurezza di sistemi AI/ML.** Valuta e protegge sistemi di machine learning e applicazioni con modelli linguistici. Usa i Libri 14-17. È un settore **nuovo e in evoluzione**: le opportunità sono interessanti, ma i ruoli con questo titolo sono ancora pochi; spesso è una specializzazione dentro AppSec o dentro un team di sicurezza.

## 6.3 Come scegliere

Non scegliere in base a una sola colonna. Usa una matrice semplice: per ogni ruolo dai un punteggio da 1 a 5 a questi criteri, e **pesa** quelli che contano di più per te:

- **interesse**: ti incuriosisce davvero?
- **accessibilità**: quanto è realistico entrarci tra 6-12 mesi?
- **orari e stile di vita**: turni o orari d'ufficio?
- **retribuzione e crescita**: quanto, e con quali prospettive?
- **compatibilità con il resto della tua vita**: lavoro attuale, tempo, eventuali consulenze.

Un percorso molto comune e sensato è **a gradini**: un ruolo di ingresso (per esempio SOC), poi una specializzazione (detection, DFIR, AppSec, sicurezza AI), poi, con l'esperienza, ruoli più autonomi. Non devi scegliere per sempre: scegli la **prossima mossa**.

## 6.4 Se ti blocchi

- Non sai cosa ti piace? Fai la prova: dedica due settimane a un'attività tipica del ruolo (per esempio analizzare avvisi, o scrivere regole Sigma) e osserva se perdi la cognizione del tempo.
- Ti attira solo ciò che paga di più? Chiediti anche che giornata vuoi vivere: un ruolo pagato bene ma insostenibile non dura.

## 6.5 Esercizio pratico

1. Costruisci la matrice: sei ruoli, cinque criteri, punteggi da 1 a 5.
2. Assegna un peso (1-3) a ciascun criterio e calcola il totale pesato di ogni ruolo.
3. Scegli **due ruoli** e per ciascuno trova tre annunci reali di lavoro (da siti di offerte): quali competenze chiedono che già hai? Quali mancano?
4. Scrivi in tre righe la tua "prossima mossa", per esempio: "Entro 6 mesi candidarmi a posizioni junior di SOC o di detection, e intanto approfondire Windows e AD".

## Verifica del capitolo

1. Perché la cybersecurity non è un solo mestiere?
2. Qual è il ruolo di ingresso più comune e quali sono i suoi pro e contro?
3. Quali libri servono a un detection engineer?
4. Perché la sicurezza dei sistemi AI è un settore "nuovo e in evoluzione"?
5. Che cosa significa scegliere "la prossima mossa" e non "il lavoro per sempre"?

# Capitolo 7: Certificazioni e formazione

## Obiettivo del capitolo

Alla fine di questo capitolo saprai decidere se, quale e quando fare una certificazione, senza spendere soldi a caso.

## 7.1 A che cosa servono davvero

Una certificazione è un **segnale** per chi seleziona i candidati: dice che qualcuno ha verificato le tue conoscenze. Non sostituisce l'esperienza, ma in fase di ingresso può aprire porte, soprattutto quando non hai lavorato nel settore. Alcune sono richieste esplicitamente negli annunci. Il Libro 13 (capitolo 3) le descrive una per una: qui trovi come **decidere**.

## 7.2 Le quattro domande

Prima di iscriverti a qualsiasi certificazione, rispondi:

1. **La chiedono gli annunci che mi interessano?** Cerca cinque annunci per il ruolo scelto nel capitolo 6 e conta quante volte compare.
2. **Quanto costa davvero?** Esame, corso, eventuali rinnovi e quota annuale. Controlla **sempre** sul sito ufficiale: prezzi e promozioni cambiano.
3. **Quanto è pratica?** Un esame di laboratorio dimostra più di un quiz a risposta multipla; lo apprezzano molti selezionatori per i ruoli tecnici.
4. **Quanto della materia ho già?** Se hai già fatto i Libri 1-12, per alcune ti basta un ripasso mirato.

## 7.3 Un ordine ragionevole

Un criterio sensato, da adattare al ruolo scelto:

1. Prima la **pratica**: laboratori, portfolio, write-up. Costano poco e valgono molto.
2. Poi **una** certificazione generale di ingresso, se gli annunci la chiedono.
3. Poi, se vai verso un ruolo specifico, **una certificazione di quel ruolo** (per esempio pratica e difensiva per il SOC, pratica offensiva per il penetration testing, di piattaforma per il cloud).
4. Le certificazioni avanzate solo dopo qualche anno di esperienza, spesso pagate dal datore di lavoro.

## 7.4 La formazione gratuita

Il percorso si basa su risorse gratuite, e ce ne sono molte: documentazione ufficiale degli strumenti, corsi e materiali aperti, video di conferenze, community. Il consiglio è sempre lo stesso: **fai** mentre studi. Un corso seguito senza pratica si dimentica in fretta.

## 7.5 Attenzione a

- **le promesse di "lavoro garantito"** e i corsi molto costosi che le fanno: diffida, e chiedi dati verificabili;
- **le scorciatoie**: i cosiddetti "dump" di domande d'esame violano le regole degli enti certificatori e svuotano il senso del titolo;
- **l'accumulo di certificazioni** senza esperienza: tre titoli di base non valgono un progetto ben fatto.

## 7.6 Se ti blocchi

- Non sai se la certificazione vale la spesa? Parlane con una persona che fa quel lavoro (anche tramite community online) e chiedi se la chiedono davvero.
- Il costo ti pesa? Rimanda: la pratica e il portfolio ti portano già lontano.

## 7.7 Esercizio pratico

1. Per due certificazioni a tua scelta, compila una tabella: argomenti, tipo di esame, costo attuale (dal sito ufficiale), validità, quanto dei Libri 1-12 coprono.
2. Cerca cinque annunci per il ruolo scelto e conta quante volte compare ogni certificazione.
3. Decidi: sì, no o "più avanti", e scrivi il perché in tre righe.
4. Se decidi di farla, scrivi le date: iscrizione, fine del ripasso, esame.

## Verifica del capitolo

1. A che cosa serve una certificazione per chi seleziona i candidati?
2. Quali sono le quattro domande da farsi prima di iscriversi?
3. Perché la pratica viene prima dei titoli?
4. Perché diffidare delle promesse di lavoro garantito?
5. Perché i "dump" di domande d'esame sono un problema?

# Capitolo 8: Lavorare: candidature, colloqui

**e freelance**

## Obiettivo del capitolo

Alla fine di questo capitolo saprai preparare una candidatura, affrontare un colloquio tecnico e valutare con prudenza il lavoro autonomo o le collaborazioni.

## 8.1 Il ponte verso il lavoro

Il Libro 13 ha trattato nel dettaglio CV, profilo online, ricerca di lavoro e colloqui. Qui trovi la sintesi operativa, da usare come lista di controllo.

## 8.2 La candidatura in sei mosse

1. **Un CV di una pagina**, con frasi "verbo, oggetto, prova" (capitolo 2) e i progetti in evidenza.
2. **Un profilo online coerente** (per esempio su un sito professionale e su GitHub), con una breve descrizione e i tre progetti.
3. **Una lista di aziende**: anche piccole e locali, società di consulenza, fornitori di servizi di sicurezza gestiti.
4. **Un messaggio breve e personale** per ciascuna candidatura: perché quell'azienda e quale prova porti.
5. **Un ritmo sostenibile**: per esempio 3-5 candidature a settimana, tenute in un foglio con data, esito e prossimo passo.
6. **Dopo ogni rifiuto, una riga di apprendimento**: che cosa miglioro? Un rifiuto è un dato, non un verdetto.

## 8.3 Il colloquio tecnico

Tipicamente ti chiedono di **spiegare**, più che di ricordare: "che cosa succede quando digito un indirizzo nel browser?", "come riconosceresti un tentativo di forza bruta nei log?", "come ti comporteresti con un avviso sospetto?". Un metodo semplice per rispondere: **che cosa so, come lo verificherei, che cosa farei dopo**. Se non sai una cosa, dillo e ragiona ad alta voce. Chi seleziona cerca metodo e onestà, non enciclopedie.

Per prepararti: rifai a voce gli esercizi dei libri, registrati mentre spieghi, e allenati con una persona fidata.

## 8.4 Il lavoro autonomo e le collaborazioni

Molte persone pensano di fare consulenza o piccoli incarichi accanto a un lavoro dipendente. È possibile, ma richiede **cautela**:

- **Il contratto con il datore di lavoro**: leggi con attenzione le clausole di esclusiva, di fedeltà e di non concorrenza. In caso di dubbio, chiedi a un consulente del lavoro o a un sindacato.
- **Fisco e partita IVA**: parla con un commercialista **prima** di fatturare, perché regimi, soglie e adempimenti cambiano nel tempo.
- **Autorizzazione scritta**: ogni attività di test o analisi su sistemi di un cliente richiede un contratto e un'autorizzazione scritta, con ambito e regole d'ingaggio chiari (Libro 6). Senza, sei fuori dalla legge.
- **Responsabilità e assicurazione**: un errore su un sistema di un cliente può avere conseguenze serie; informati su che cosa copre un'eventuale polizza professionale.
- **Riservatezza**: non porti mai dati di un cliente nel tuo portfolio.
- **Ordine di priorità**: all'inizio è più prudente fare **piccole attività a basso rischio** (documentazione, formazione, revisioni di base, consulenza su procedure) che incarichi tecnici critici.

Questo libro non è una consulenza legale o fiscale: per le tue decisioni, rivolgiti ai professionisti giusti.

## 8.5 Segnalare una vulnerabilità

Se trovi per caso un problema in un servizio reale, **non** provare a "verificarlo meglio" entrando nel sistema: potresti commettere un reato (in Italia, per esempio, l'accesso abusivo a un sistema informatico è previsto dal codice penale; per i dettagli chiedi a un legale). Il comportamento corretto è la **divulgazione responsabile**: segnala in privato, seguendo le regole del fornitore, senza pubblicare finché non c'è una correzione. Molte organizzazioni hanno una pagina di contatto per la sicurezza o programmi ufficiali di segnalazione.

I programmi di **bug bounty** esistono, ma attenzione alle aspettative: i compensi sono molto variabili e spesso poco regolari, soprattutto all'inizio. Meglio considerarli un modo per fare pratica legale, non una fonte di reddito su cui contare.

## 8.6 Se ti blocchi

- Ti paralizza candidarti? Parti con una sola candidatura al giorno, anche imperfetta: il primo invio è il più difficile.
- Il colloquio ti agita? Allenati a spiegare a voce un esercizio ogni giorno per due settimane.

## 8.7 Esercizio pratico

1. Prepara il CV di una pagina e fallo leggere a qualcuno.
2. Crea il foglio di tracciamento delle candidature con le colonne: azienda, data, esito, prossimo passo.
3. Scrivi la risposta a voce, in tre parti (che cosa so, come verificherei, che cosa farei dopo), a tre domande tecniche a scelta.
4. Se pensi al lavoro autonomo, scrivi una lista di tre domande da fare al commercialista e al consulente del lavoro prima di cominciare.

## Verifica del capitolo

1. Quali sono le sei mosse di una candidatura?
2. Qual è un metodo semplice per rispondere a una domanda tecnica?
3. Perché serve un'autorizzazione scritta per ogni test su sistemi di un cliente?
4. Che cos'è la divulgazione responsabile?
5. Perché non conviene contare sul bug bounty come reddito?

# Capitolo 9: Il piano dei prossimi 90 giorni

## Obiettivo del capitolo

Alla fine di questo capitolo avrai un piano di 12 settimane, realistico per circa un'ora al giorno, e un diario di studio che non ti punisce.

## 9.1 Un piano che si adatta alla vita reale

Un piano perfetto che non si segue vale meno di uno semplice che si segue. Le regole di questo:

- **un'ora al giorno** come riferimento, ma i giorni da 15 minuti **contano**;
- **cinque giorni di studio, uno leggero, uno libero**;
- **un solo obiettivo per settimana**;
- **nessun recupero**: se salti, non rimedi il giorno dopo, riparti dal compito successivo. Il recupero crea ansia e abbandono;
- **si misura ciò che si fa**, non ciò che si salta.

## 9.2 Le 12 settimane

**Settimane 1-2: consolidare.** Autovalutazione (capitolo 4), ripasso a richiamo attivo delle tre aree più deboli, rifare da zero tre esercizi chiave. Obiettivo: sapere con precisione dove sei.

**Settimane 3-4: primo progetto in vetrina.** Scegli uno dei tre progetti del capitolo 5 e portalo a livello "pubblicabile": README, limiti, pulizia, pubblicazione su GitHub. Obiettivo: una pagina web che puoi mostrare.

**Settimane 5-6: colmare una lacuna.** Prendi l'area più debole (per esempio Windows e Active Directory, o il penetration test etico) e fai laboratori pratici su piattaforme legali. Scrivi un write-up.

**Settimane 7-8: secondo progetto.** Un rapporto completo, per esempio una timeline di incidente (Libro 12) o l'analisi di un malware di prova (Libro 8), scritto come lo scriverebbe un professionista.

**Settimane 9-10: la vetrina e le candidature.** CV, profilo online, lista di aziende, tracciamento. Prime candidature, con un ritmo sostenibile.

**Settimane 11-12: colloqui e decisione.** Colloqui simulati a voce, revisione del piano, decisione sulla certificazione (capitolo 7), pianificazione dei 90 giorni successivi.

## 9.3 Il diario di studio

Un diario aiuta perché rende visibile ciò che fai, e quando sei stanco o demotivato ti ricorda che il lavoro c'è. Ma un diario con "strisce" (giorni consecutivi) è pericoloso: appena la striscia si rompe, molti abbandonano. Questo diario **non ha strisce**: conta i giorni in cui hai studiato nelle ultime quattro settimane e le ore totali. Saltare un giorno non cancella nulla.

Salva come `diario.py`:

```
 # diario.py - un diario di studio che non ti punisce
 import csv
 import os
 from datetime import date, timedelta
```

```
 CAMPI = ["data", "minuti", "libro", "nota"]
```

```
 def aggiungi(file, giorno, minuti, libro, nota=""):
     nuovo = not os.path.exists(file)
     with open(file, "a", newline="", encoding="utf-8") as f:
         w = csv.writer(f)
         if nuovo:
             w.writerow(CAMPI)
         w.writerow([giorno.isoformat(), minuti, libro, nota])
```

```
 def leggi(file):
     if not os.path.exists(file):
         return []
     with open(file, newline="", encoding="utf-8") as f:
         return list(csv.DictReader(f))
```

```
 def riepilogo(file, oggi, giorni=28):
     inizio = oggi - timedelta(days=giorni - 1)
     righe = [r for r in leggi(file)
              if inizio <= date.fromisoformat(r["data"]) <= oggi]
     attivi = {r["data"] for r in righe}
     minuti = sum(int(r["minuti"]) for r in righe)
     print("ultimi %d giorni:" % giorni)
     print("  giorni con studio: %d su %d" % (len(attivi), giorni))
     print("  ore totali: %.1f" % (minuti / 60))
     if attivi:
         print("  media nei giorni attivi: %d minuti"
               % (minuti // len(attivi)))
     return len(attivi)
```

```
 if __name__ == "__main__":
     import sys
     FILE = "diario.csv"
     if len(sys.argv) >= 4 and sys.argv[1] == "aggiungi":
         nota = sys.argv[4] if len(sys.argv) > 4 else ""
         aggiungi(FILE, date.today(), int(sys.argv[2]), sys.argv[3], nota)
         print("aggiunto. Bravo, anche i 10 minuti contano.")
     elif len(sys.argv) == 2 and sys.argv[1] == "riepilogo":
         riepilogo(FILE, date.today())
     else:
         print("uso: python3 diario.py aggiungi MINUTI LIBRO [NOTA]")
         print("     python3 diario.py riepilogo")
```

Poi, per provarlo con dati **inventati**, salva `prova_diario.py`:

```
 import os
 from datetime import date
```

```
 import diario
```

```
 FILE = "diario_prova.csv"
 if os.path.exists(FILE):
     os.remove(FILE)
```

```
 # dati INVENTATI: 12 giorni di studio in 4 settimane, con pause
 giorni = [1, 2, 3, 5, 6, 9, 10, 15, 16, 17, 22, 24]
 for g in giorni:
     diario.aggiungi(FILE, date(2027, 1, g), 50 if g % 2 else 35,
                     "Libro 15", "esercizio %d" % g)
```

```
 oggi = date(2027, 1, 28)
 diario.riepilogo(FILE, oggi)
```

```
 print()
 print("Nessuna striscia da spezzare: conta quanto hai fatto,")
 print("non quanto hai saltato. Si riparte da oggi.")
```

Risultato:

```
 ultimi 28 giorni:
   giorni con studio: 12 su 28
   ore totali: 8.5
   media nei giorni attivi: 42 minuti
```

```
 Nessuna striscia da spezzare: conta quanto hai fatto,
 non quanto hai saltato. Si riparte da oggi.
```

Nell'uso vero, ogni sera aggiungi una riga (minuti, libro e una nota facoltativa):

```
 python3 diario.py aggiungi 45 "Libro 10" "Sysmon"
```

E ogni domenica guardi il riepilogo:

```
 python3 diario.py riepilogo
```

Il programma salva tutto in un file `diario.csv` nella stessa cartella, con la data di oggi. Se lo lanci senza argomenti ti ricorda come si usa.

## 9.4 Come ridurre la distanza con il lavoro vero

Nel capitolo 4 abbiamo detto che cosa nessun libro può darti. Per ridurre la distanza:

- **Collabora**: contribuisci a un progetto open source di sicurezza, anche solo con la documentazione o la correzione di errori.
- **Partecipa a una community**: gruppi locali, eventi, sessioni di CTF a squadre. Imparerai molto dagli altri e ti conosceranno.
- **Fai domande ben formulate** e rispondi a quelle degli altri: spiegare consolida.
- **Cerca un mentore**: qualcuno più avanti, anche solo per una conversazione al mese.
- **Estendi il progetto del Libro 17**: ripeti la pipeline su dati sintetici nuovi, aggiungi una regola di rilevamento in più, scrivi la scheda del sistema in una versione migliore e mostrala a una persona più esperta.
- **Fai esperienza assistita**: tirocini, volontariato per associazioni (con regole e autorizzazioni chiare), progetti con altri studenti.

## 9.5 Se ti blocchi

- Hai saltato una settimana intera? Non recuperare: scegli il compito più piccolo della settimana in corso e fai quello.
- Il piano ti sembra troppo? Dimezzalo: sei settimane invece di dodici, stesse tappe.
- `ModuleNotFoundError: diario`: lancia i comandi dalla cartella dove si trova `diario.py`.

## 9.6 Esercizio pratico

1. Scrivi il tuo piano di 12 settimane: una riga per settimana, con un solo obiettivo.
2. Salva il diario ed esegui la prova. Poi aggiungi la prima riga vera.
3. Scegli l'orario fisso della sessione quotidiana e il compito scritto la sera prima.
4. Scrivi una regola per i giorni "no": che cosa fai quando proprio non ce la fai (per esempio 10 minuti di richiamo attivo e basta).
5. Fissa la data della prima revisione del piano, dopo 4 settimane.

## Verifica del capitolo

1. Perché non si recuperano i giorni saltati?
2. Qual è l'obiettivo delle settimane 3-4?
3. Perché il diario non usa strisce?
4. Come si può ridurre la distanza con il lavoro vero?
5. Che cosa fai se il piano ti sembra troppo pesante?

# Capitolo 10: Etica, aggiornamento e il tuo

**cammino**

## Obiettivo del capitolo

Alla fine di questo capitolo avrai un metodo per le scelte difficili, un sistema per restare aggiornato senza esserne sommerso, e una chiusura per la serie.

## 10.1 Le tre domande prima di agire

Nel lavoro vero arriveranno situazioni grigie: un cliente che chiede di spingersi oltre l'ambito, un collega che vuole una scorciatoia, una vulnerabilità trovata per caso. Prima di agire, fatti tre domande:

1. **Ho un'autorizzazione scritta per questo, esattamente per questo?** Se no, mi fermo e chiedo.
2. **Potrei causare un danno a persone, dati o servizi?** Se sì, riduco l'impatto o rinuncio.
3. **Sarei tranquillo se questa azione fosse spiegata in pubblico, a un giudice o a un giornalista?** Se no, non la faccio.

E una regola in più: **se hai un dubbio, fermati e chiedi**. Nessuno è mai stato licenziato per aver chiesto un permesso; molti hanno avuto guai per averlo dato per scontato.

## 10.2 Restare aggiornati senza annegare

Il settore cambia ogni settimana. Non puoi seguire tutto: devi scegliere **poche fonti** e un ritmo.

- **Fonti istituzionali**: per l'Italia l'Agenzia per la Cybersicurezza Nazionale (ACN) e il CSIRT Italia; a livello europeo ENISA; negli Stati Uniti la CISA. Pubblicano avvisi e linee guida.
- **Documentazione ufficiale** degli strumenti che usi: è la fonte più affidabile.
- **Blog tecnici e rapporti di analisi** di aziende e ricercatori noti per la qualità: un buon modo per vedere come si scrive un'analisi.
- **Mappe e standard**: MITRE ATT&CK (Libro 7), OWASP (Libri 5 e 16), e le loro versioni correnti. Verificale sempre sui siti ufficiali.
- **Newsletter e podcast** selezionati: due o tre, non venti.

Una regola di igiene: **20 minuti a settimana** per leggere le novità, a ora fissa, con un taccuino dove scrivi una riga su ciò che hai imparato. Se salti, non recuperi.

## 10.3 Sostenibilità

Questo settore può essere stressante: turni, emergenze, senso di responsabilità. Pianificalo come una maratona:

- **dormi e fai pause**: un analista stanco commette errori;
- **separa il lavoro dal resto della vita** quando puoi;
- **chiedi aiuto** al team quando un caso è troppo grande;
- **coltiva interessi fuori dallo schermo**.

Se senti che lo stress diventa pesante, parlane con persone di fiducia o con un professionista: è una cosa seria e non una debolezza.

## 10.4 Il bilancio finale

Rileggi il capitolo 1 e confronta: all'inizio non sapevi che cos'è un indirizzo IP, e ora puoi spiegare come si attacca e si difende un'applicazione web, leggere una cattura di rete, scrivere una regola di rilevamento, costruire un rilevatore con il machine learning e capire come proteggerlo. Non hai finito di imparare, e nessuno finisce mai: ma hai un metodo, delle basi e un piano.

Sei arrivato a questo punto con **un'ora al giorno** e risorse gratuite. Quando ti sembrerà di non andare avanti, ricorda che il progresso in questo campo non è una linea retta: è fatto di plateau e di salti. Il plateau è il momento in cui si consolida.

## 10.5 Se ti blocchi

- Un dubbio etico che non sai sciogliere? Non decidere da solo: chiedi a una persona esperta, a un responsabile o a un legale.
- Ti senti un impostore? È un'esperienza diffusissima, anche tra i professionisti. Torna alla lista delle prove del capitolo 2: sono fatti.

## 10.6 Esercizio pratico

1. Scrivi le tre domande del paragrafo 10.1 su un biglietto e tienilo con te.
2. Scegli al massimo cinque fonti per aggiornarti e fissa l'orario settimanale.
3. Per un caso di tua invenzione (un cliente che ti chiede di "dare un'occhiata" a un sito che non è suo), scrivi come risponderesti, usando le tre domande.
4. Scrivi una lettera a te stesso tra un anno: dove vuoi essere e che cosa avrai fatto.

## Verifica del capitolo

1. Quali sono le tre domande prima di agire?
2. Perché è meglio poche fonti di aggiornamento?
3. Qual è la regola per i dubbi etici?
4. Perché il plateau fa parte dell'apprendimento?
5. A chi puoi chiedere aiuto se lo stress diventa pesante?

## Conclusione della serie

Questo è l'ultimo libro della serie. Non ti ha insegnato un nuovo strumento: ti ha restituito il quadro, ti ha aiutato a misurarti e ti ha lasciato un piano. Il resto lo scrivi tu, un'ora alla volta.

Tre cose da portare con te. **Autorizzazione**: agisci solo dove ne hai il diritto. **Metodo**: leggi, prova, misura, documenta. **Umiltà**: sapere che cosa non sai è parte della competenza.

In bocca al lupo per tutto quello che verrà. Se vorrai, potrai sempre tornare a un libro, rifare un esercizio, preparare un colloquio o riguardare il tuo piano.
