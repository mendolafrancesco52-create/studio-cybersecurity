# Libro 17: domande scritte a mano, derivate dal testo. Livello: 0 Facile, 1 Medio, 2 Difficile.
# (livello, (domanda, [giusta, sbagliata, sbagliata, sbagliata], 0, spiegazione))  oppure  (livello, (affermazione, vero?, spiegazione))
EXTRA = {}

EXTRA[1] = [
 (0, ("Che cos'è una pipeline di rilevamento?", ["Una catena di passaggi che porta dai dati grezzi agli alert", "Un tipo di modello di machine learning", "Un programma che cancella i log vecchi", "Un elenco di attacchi noti"], 0, "È la catena: raccolta, validazione, previsione, alert, revisione, monitoraggio, aggiornamento.")),
 (0, ("Che tipo di dati usa il laboratorio di questo libro?", ["Dati sintetici, inventati da un programma", "Log reali di un'azienda", "Dati scaricati da un SIEM pubblico", "Dati del tuo computer personale"], 0, "Tutto è sintetico: non tocchi sistemi o dati di altri.")),
 (0, ("Vero o falso? Un modello che funziona sul tuo computer è già un sistema pronto per la produzione.", False, "Servono dati affidabili, controlli, alert, monitoraggio e manutenzione.")),
 (1, ("Quale passaggio viene subito dopo la raccolta dei dati?", ["La validazione", "Il riaddestramento", "La revisione dell'analista", "Il rollback"], 0, "Prima si controlla che i dati siano fatti come ci si aspetta.")),
 (1, ("Nell'analogia del libro, il modello che funziona sul tuo computer è come...", ["Una ricetta riuscita in cucina di casa, che non è ancora un ristorante", "Un'auto già pronta per la gara", "Un archivio di documenti", "Una cassaforte"], 0, "Per il ristorante servono fornitori, controlli, orari e qualcuno che risponde se qualcosa va storto.")),
 (1, ("Che cosa rappresenta una riga dei dati di laboratorio?", ["Un account in una finestra di un'ora", "Un singolo pacchetto di rete", "Un file sospetto", "Un utente per tutta la settimana"], 0, "Con tentativi, falliti, IP distinti, ore notturne e paesi.")),
 (1, ("Vero o falso? Nei dati di laboratorio ci sono anche utenti normali 'rumorosi' che somigliano a un attacco.", True, "Come nella realtà: chi sbaglia più volte la password può sembrare un attaccante.")),
 (2, ("Perché nel laboratorio gli attacchi sono solo circa il 5% delle righe?", ["Perché nella realtà gli attacchi sono rari e questo rende il problema più difficile", "Per rendere più veloce l'addestramento", "Perché il modello non potrebbe imparare di più", "Per risparmiare memoria"], 0, "Gli eventi sospetti sono pochi: il sistema deve trovarli senza sommergere gli analisti.")),
 (2, ("Quale di queste cose NON fa parte della pipeline descritta nel capitolo?", ["Un attacco automatico contro altri sistemi", "La revisione dell'analista", "Il monitoraggio", "L'aggiornamento del modello"], 0, "La pipeline è difensiva e lavora solo sul laboratorio.")),
 (2, ("Un collega dice: 'Il modello ha ottimi risultati nel notebook, mettiamolo subito in produzione'. Che cosa manca di più?", ["Controllo dei dati, alert leggibili, monitoraggio e manutenzione", "Un modello più grande", "Un nome più elegante", "Più feature a caso"], 0, "I risultati in laboratorio non dicono nulla su dati sporchi, cambiamenti nel tempo e carico degli analisti.")),
]

EXTRA[2] = [
 (0, ("A che cosa serve lo schema dei dati?", ["A descrivere colonne, tipi e valori ammessi", "A colorare i grafici", "A cifrare il file", "A velocizzare il modello"], 0, "Permette di riconoscere ciò che non è come ci si aspetta.")),
 (0, ("Dove finiscono le righe scartate?", ["In quarantena, con il motivo", "Nel cestino, senza traccia", "Nel modello, che le impara", "Direttamente nel SIEM"], 0, "Si salvano per poterle analizzare.")),
 (0, ("Vero o falso? Il modello si lamenta se gli dai un valore assurdo.", False, "Il modello risponde comunque con sicurezza: per questo i dati si controllano prima.")),
 (1, ("Che cosa si fa se manca un'intera colonna?", ["Ci si ferma con un errore chiaro", "Si inventa la colonna a caso", "Si continua ignorando il problema", "Si cancella lo storico"], 0, "Senza la colonna non ha senso continuare.")),
 (1, ("Perché non conviene fermare tutto alla prima riga strana?", ["Basta una riga su mille per bloccare il sistema", "Perché le righe strane sono sempre attacchi", "Perché il file va cancellato", "Perché il modello le corregge da solo"], 0, "Si scartano le righe sbagliate e si continua con le altre.")),
 (1, ("Nell'esercizio, quale delle tre righe aggiunte viene scartata perché incoerente?", ["Quella con più tentativi falliti che tentativi totali", "Quella con tutti i valori a zero", "Nessuna delle tre", "Solo la prima"], 0, "Falliti non può superare i tentativi totali.")),
 (1, ("Vero o falso? Se improvvisamente il 30% delle righe viene scartato, il problema è nelle singole righe.", False, "È probabile che sia cambiato qualcosa a monte, e qualcuno deve guardare.")),
 (2, ("Un valore è fuori dall'intervallo dello schema. Quale azione è coerente con il capitolo?", ["Scartare la riga, registrare il motivo e continuare", "Correggere il valore con la media senza dirlo", "Fermare tutta la pipeline per sempre", "Fare finta di niente"], 0, "Scarta, salva in quarantena con il motivo, avvisa se gli scarti sono troppi.")),
 (2, ("Perché i limiti dello schema non devono essere perfetti?", ["Bastano limiti che escludano l'impossibile", "Perché tanto il modello li ignora", "Perché il limite non si può cambiare", "Perché i numeri non contano"], 0, "Il compito dello schema è escludere ciò che non può essere vero, non descrivere ogni dettaglio.")),
 (2, ("Quale caso è un motivo MALEVOLO per cui possono arrivare dati sbagliati?", ["Qualcuno prova a far sbagliare o fallire il sistema", "Un file tagliato a metà", "Una colonna rinominata dopo un aggiornamento", "Un sensore rotto"], 0, "Gli altri sono guasti banali; il primo è un tentativo deliberato.")),
]

EXTRA[3] = [
 (0, ("Che cosa contiene la scheda del modello?", ["Versione, data, dati usati, feature e impronta", "Solo il nome dell'autore", "Le password degli utenti", "Il codice del SIEM"], 0, "È un piccolo file JSON accanto al modello.")),
 (0, ("A che cosa serve l'impronta (hash) del modello?", ["A scoprire se il file è stato modificato", "A rendere il modello più veloce", "A rendere il modello più preciso", "A comprimere il file"], 0, "Cambia anche con un solo byte diverso.")),
 (0, ("Vero o falso? Un modello in produzione si tratta come un programma, con nome e versione.", True, "Così si sa sempre quale versione è attiva.")),
 (1, ("Che cosa fa il programma se l'impronta non coincide?", ["Non carica il modello", "Lo carica lo stesso e lo segnala", "Lo cancella", "Lo riaddestra automaticamente"], 0, "Non carichi un file che potrebbe essere stato modificato.")),
 (1, ("Perché si fissa il seme casuale (random_state)?", ["Per riottenere lo stesso risultato a parità di dati", "Per addestrare più in fretta", "Per aumentare la precisione", "Per nascondere il modello"], 0, "Fa parte della riproducibilità.")),
 (1, ("Vero o falso? L'impronta garantisce che il contenuto del modello sia buono.", False, "Dice solo che il file non è stato modificato dopo di te, come un sigillo sulla confezione.")),
 (1, ("Che formato ha la scheda del modello nel laboratorio?", ["JSON", "Immagine PNG", "Foglio Excel", "File audio"], 0, "È un file JSON salvato accanto al modello.")),
 (2, ("Dopo aver cambiato n_estimators e ri-addestrato, che cosa succede all'impronta?", ["Cambia, perché il file è diverso", "Resta uguale", "Diventa zero", "Dipende dal sistema operativo"], 0, "Il file salvato è diverso, quindi l'hash cambia.")),
 (2, ("Quale informazione è utile nella scheda fra sei mesi, quando il modello sbaglierà?", ["Con quali dati e parametri è stato addestrato", "Il colore del terminale", "La velocità del computer", "L'ora del pranzo"], 0, "Serve a capire perché sbaglia e a riprodurlo.")),
 (2, ("Un attaccante può scrivere sia nel modello sia nella scheda. L'impronta nella scheda basta?", ["No: può cambiare entrambi, quindi la scheda va custodita dove non si può modificare", "Sì, l'hash non si può cambiare", "Sì, se il file è grande", "No, ma solo per i file piccoli"], 0, "Per questo nel capitolo 9 la scheda o la sua impronta stanno in un posto a sola lettura.")),
]

EXTRA[4] = [
 (0, ("Che cos'è l'elaborazione a lotti?", ["Valutare periodicamente i dati accumulati", "Valutare un evento appena arriva", "Addestrare un modello al giorno", "Cancellare i dati vecchi"], 0, "Ogni ora o ogni notte si valutano tutti i dati nuovi insieme.")),
 (0, ("Che numero produce il modello per ogni riga?", ["Un punteggio tra 0 e 1", "Un nome di attacco", "Una password", "Un indirizzo IP"], 0, "Esprime quanto è probabile un attacco.")),
 (0, ("Vero o falso? Per un SOC junior spesso i lotti bastano.", True, "Sono semplici e robusti, e un alert dopo pochi minuti è comunque utile.")),
 (1, ("Quando conviene il tempo reale?", ["Quando la risposta deve essere immediata", "Sempre, perché è più moderno", "Mai", "Solo di notte"], 0, "Ha senso solo se c'è un motivo concreto, perché è più complesso da gestire e proteggere.")),
 (1, ("Come va trattato l'input del programma che valuta i dati?", ["Come input non fidato, da validare", "Come sempre corretto", "Come già cifrato", "Come irrilevante"], 0, "Lo hai imparato nei Libri 5 e 16.")),
 (1, ("Chi decide se una riga è un attacco?", ["La soglia scelta dalle persone", "Il modello da solo", "Il file CSV", "Il sistema operativo"], 0, "Il modello dà un numero: la decisione passa dalla soglia.")),
 (1, ("Vero o falso? La soglia va nascosta dentro il modello, così non si cambia per sbaglio.", False, "Va tenuta fuori, dove si cambia facilmente, e la soglia usata va scritta nel log.")),
 (2, ("Che cos'è la latenza?", ["Il tempo tra l'arrivo di un dato e il risultato", "Il numero di alert al giorno", "La precisione del modello", "La dimensione del file"], 0, "Nei lotti è più alta che nel tempo reale.")),
 (2, ("Nell'esercizio, perché una riga sporca non deve arrivare al modello?", ["Perché il modello risponderebbe comunque con sicurezza a dati senza senso", "Perché il modello si romperebbe sempre", "Perché sarebbe illegale", "Perché rallenta il disco"], 0, "Per questo la validazione sta sempre davanti al modello.")),
 (2, ("Quale scelta è più coerente con un sistema semplice e robusto?", ["Valutare a lotti ogni ora e registrare soglia e versione nel log", "Valutare ogni evento in tempo reale senza controlli", "Cambiare soglia senza scriverlo", "Saltare la validazione per velocità"], 0, "Semplicità, controlli e tracciabilità.")),
]

EXTRA[5] = [
 (0, ("Che formato usa il laboratorio per gli eventi destinati al SIEM?", ["JSON Lines, un evento per riga", "Un file audio", "Un'immagine", "Un foglio di calcolo"], 0, "Ogni riga di eventi.jsonl è un evento JSON completo.")),
 (0, ("A che cosa serve la priorità di un alert?", ["A decidere in che ordine guardarlo", "A cifrarlo", "A cancellarlo", "A inviarlo al modello"], 0, "L'analista deve sapere che cosa guardare per primo.")),
 (0, ("Vero o falso? Un punteggio da solo basta all'analista.", False, "Servono anche chi, quando, quanto è grave, quale modello e perché.")),
 (1, ("Con le soglie del capitolo, che priorità ha un punteggio di 0,75?", ["Media", "Alta", "Nessun alert", "Critica"], 0, "Da 0,60 a 0,90 la priorità è media.")),
 (1, ("Con le soglie del capitolo, che cosa succede a un punteggio di 0,40?", ["Nessun alert", "Priorità media", "Priorità alta", "Viene cancellato il modello"], 0, "Sotto 0,60 la riga resta solo nei dati.")),
 (1, ("Che cos'è il contesto di un alert?", ["Le informazioni che aiutano a capire perché è scattato", "Il colore dell'alert", "Il nome dell'analista", "Il numero della versione di Python"], 0, "Per esempio le feature che hanno pesato.")),
 (1, ("Vero o falso? Un sistema molto rumoroso può diventare un problema di sicurezza.", True, "Gli analisti smettono di leggere gli alert, compresi quelli veri.")),
 (2, ("Perché bastano pochi livelli di priorità?", ["Perché l'analista deve decidere in fretta, non studiare venti gradini", "Perché il SIEM accetta solo due valori", "Perché il modello non può fare di più", "Perché i livelli costano"], 0, "Una scala semplice aiuta a scegliere.")),
 (2, ("Un sistema genera 500 alert al giorno e 480 sono inutili. Qual è il rischio principale?", ["Gli analisti smettono di leggerli, anche i 20 veri", "Il modello si rompe", "Il SIEM si spegne", "I dati diventano sintetici"], 0, "È la stanchezza da alert.")),
 (2, ("Perché è utile usare nomi di campo coerenti con quelli delle altre regole del SIEM?", ["Perché l'analista trova l'alert dove se lo aspetta", "Perché il SIEM altrimenti si blocca", "Perché i nomi sono segreti", "Perché riduce il numero di alert"], 0, "Coerenza e leggibilità.")),
]

EXTRA[6] = [
 (0, ("Che cos'è un falso positivo?", ["Un alert su un evento normale", "Un attacco non rilevato", "Un attacco rilevato", "Un file danneggiato"], 0, "Costa tempo agli analisti.")),
 (0, ("Che cos'è un falso negativo?", ["Un attacco reale senza alert", "Un alert su un evento normale", "Un file cancellato", "Una soglia troppo bassa"], 0, "È il caso più pericoloso: nessuno lo vede.")),
 (0, ("Vero o falso? Abbassare la soglia aumenta i falsi positivi.", True, "Aumenta il richiamo, ma anche gli alert falsi.")),
 (1, ("Che cosa misura la precisione?", ["Quanti degli alert generati erano davvero attacchi", "Quanti attacchi sono stati trovati", "Quanti dati ci sono", "Quanto è veloce il sistema"], 0, "Precisione 0,90 = 9 alert su 10 sono utili.")),
 (1, ("Che cosa misura il richiamo?", ["Quanti degli attacchi veri sono stati trovati", "Quanti alert sono giusti", "Quanti utenti ci sono", "Quanti file ci sono"], 0, "Richiamo 0,95 = sfugge un attacco su venti.")),
 (1, ("Nell'analogia, una rete con la maglia stretta...", ["Prende quasi tutti i pesci ma anche molti stivali", "Prende pochi pesci ma tutti giusti", "Non prende nulla", "Prende solo stivali"], 0, "Richiamo alto, precisione bassa.")),
 (1, ("Vero o falso? Un modello che dice sempre 'normale' ha un'ottima accuratezza ed è utile.", False, "Con il 95% di eventi normali ha il 95% di accuratezza ma non trova nessun attacco.")),
 (2, ("Quando si alza la soglia, che cosa succede in genere?", ["Meno alert, meno falsi positivi, richiamo più basso", "Più alert e più richiamo", "Nessun cambiamento", "Il modello si riaddestra"], 0, "È il compromesso del capitolo.")),
 (2, ("Per un account amministrativo, quale scelta è coerente?", ["Preferire di non perdere nulla, cioè richiamo alto", "Preferire pochi alert a ogni costo", "Non usare alcuna soglia", "Ignorare i falsi negativi"], 0, "Più è critica l'attività, più costa un attacco mancato.")),
 (2, ("Perché registrare le decisioni degli analisti sugli alert?", ["Sono nuove etichette per migliorare il sistema", "Per punire gli analisti", "Per cancellare gli alert vecchi", "Per ridurre la deriva"], 0, "Il feedback è il modo più economico per avere dati etichettati freschi.")),
]

EXTRA[7] = [
 (0, ("Che cos'è la deriva dei dati?", ["Il cambiamento nel tempo dei dati in ingresso rispetto a quelli di addestramento", "Un errore del file CSV", "Un tipo di attacco di rete", "Un tipo di modello"], 0, "Il modello continua a rispondere con sicurezza ma sbaglia più spesso.")),
 (0, ("Che cosa misura l'indice PSI?", ["Quanto è cambiata una distribuzione", "La velocità del sistema", "La grandezza del file", "Il numero di alert"], 0, "Vicino a zero significa stabile.")),
 (0, ("Vero o falso? Il mondo cambia, quindi un modello può peggiorare anche senza che nessuno lo tocchi.", True, "Cambiano le abitudini degli utenti e dei sistemi.")),
 (1, ("Con la regola del libro, un PSI di 0,05 è...", ["Stabile", "In attenzione", "In deriva", "Un errore"], 0, "Sotto 0,10 è stabile.")),
 (1, ("Con la regola del libro, un PSI di 0,40 è...", ["Deriva", "Stabile", "Un'attenzione leggera", "Impossibile"], 0, "Oltre 0,25 è probabile un problema.")),
 (1, ("Che differenza c'è tra deriva dei dati e deriva del concetto?", ["La prima cambia i dati in ingresso, la seconda cambia il legame con ciò che si prevede", "Sono la stessa cosa", "La prima riguarda l'hardware, la seconda il software", "La prima è rara, la seconda è un attacco"], 0, "Per esempio, gli attaccanti adottano una tecnica nuova.")),
 (1, ("Vero o falso? Il PSI di un file confrontato con se stesso è circa zero.", True, "Le due distribuzioni sono uguali.")),
 (2, ("Nell'esperimento, che cosa è successo con i dati derivati?", ["Gli alert sono saliti e la precisione è crollata", "Il modello è migliorato", "Non è cambiato nulla", "Il file è stato scartato"], 0, "Il modello scambia le nuove abitudini normali per attacchi.")),
 (2, ("Perché la deriva si controlla sui dati prima di conoscere gli errori?", ["Perché le etichette arrivano dopo, dagli analisti", "Perché i dati non hanno errori", "Perché il modello lo richiede", "Perché costa meno memoria"], 0, "Avere un segnale precoce è utile.")),
 (2, ("Che cosa faresti con tre giorni consecutivi di DERIVA?", ["Indagare e valutare il riaddestramento", "Ignorarli", "Cancellare lo storico", "Alzare tutte le soglie senza guardare"], 0, "Una deriva persistente è un motivo per agire con un confronto controllato.")),
]

EXTRA[8] = [
 (0, ("Che cos'è il rollback?", ["Il ritorno alla versione precedente", "Un nuovo addestramento", "Un tipo di alert", "Un file cifrato"], 0, "Si fa quando la versione nuova dà problemi.")),
 (0, ("Che cos'è la modalità ombra?", ["Il modello nuovo valuta in parallelo senza influenzare gli alert", "Un modello senza scheda", "Un modo per nascondere gli alert", "Un tipo di log"], 0, "Si confrontano solo i risultati.")),
 (0, ("Vero o falso? Un modello nuovo è automaticamente migliore del vecchio.", False, "Va confrontato su dati che nessuno dei due ha visto.")),
 (1, ("Che cosa dice il registro dei modelli?", ["Quale versione è attiva e quale era la precedente", "Quanti dati ci sono", "Chi ha scritto il libro", "Quali password usare"], 0, "Rende il rollback semplice.")),
 (1, ("Quale NON è una delle quattro spie da monitorare?", ["Il colore dei grafici", "Lo stato della pipeline", "I dati scartati e la deriva", "La qualità, quando arrivano le etichette"], 0, "Le quattro: stato, dati, alert, qualità.")),
 (1, ("Quando ha senso riaddestrare?", ["Quando c'è un motivo, come una deriva confermata", "Ogni ora a prescindere", "Mai", "Solo quando il computer è lento"], 0, "E la regola va scritta in anticipo.")),
 (1, ("Vero o falso? Un improvviso zero alert può essere sospetto quanto un picco.", True, "Può voler dire che il sistema è rotto.")),
 (2, ("Nell'esperimento, qual è il compromesso della v2 rispetto alla v1?", ["Meno falsi positivi e un richiamo un po' più basso", "Più alert e più richiamo", "Nessun cambiamento", "Prestazioni peggiori in tutto"], 0, "Il confronto mostra precisione maggiore e richiamo leggermente minore.")),
 (2, ("Perché il banco di prova non deve contenere righe usate per addestrare la v2?", ["Altrimenti il confronto è truccato: il modello conosce già le risposte", "Perché il file sarebbe troppo grande", "Perché il modello si romperebbe", "Perché le etichette sparirebbero"], 0, "Un confronto onesto richiede dati mai visti.")),
 (2, ("Perché scrivere in anticipo la regola di riaddestramento?", ["Per non decidere sotto pressione", "Per risparmiare spazio", "Perché lo impone Python", "Per evitare la deriva"], 0, "Per esempio: se la precisione scende sotto 0,80 per una settimana.")),
]

EXTRA[9] = [
 (0, ("Che cosa significa minimizzazione dei dati?", ["Conservare solo i dati strettamente necessari", "Comprimere i file", "Cancellare tutto ogni giorno", "Usare più dati possibile"], 0, "Per il tempo che serve e con accesso limitato.")),
 (0, ("A che cosa serve una pseudonimizzazione?", ["A non mostrare il nome vero nei log", "A cifrare il modello", "A velocizzare la pipeline", "A creare alert"], 0, "Un codice calcolato dal nome con una chiave segreta.")),
 (0, ("Vero o falso? Un segreto va scritto nel codice così non si perde.", False, "Non va mai scritto nel codice né nei log.")),
 (1, ("Che cosa protegge l'impronta del modello?", ["La sostituzione o modifica del file", "La deriva dei dati", "La privacy degli utenti", "Gli errori dell'analista"], 0, "È l'integrità del file.")),
 (1, ("Perché non caricare mai un modello di cui non si conosce l'origine?", ["I file joblib possono contenere codice", "Perché sono troppo pesanti", "Perché non hanno nome", "Perché sono sempre scorretti"], 0, "Caricare un file non fidato può eseguire codice.")),
 (1, ("Che cosa succede con lo stesso account e la stessa chiave?", ["Si ottiene sempre lo stesso pseudonimo", "Ogni volta un codice diverso", "Il codice è vuoto", "L'account viene bloccato"], 0, "Così si possono contare gli eventi dello stesso account.")),
 (1, ("Vero o falso? Un pseudonimo non è più un dato personale.", False, "Resta un dato personale e va protetto.")),
 (2, ("Perché la scheda del modello o la sua impronta vanno custodite dove chi esegue la pipeline non può modificarle?", ["Un attaccante che modifica anche la scheda aggira il controllo", "Per risparmiare spazio", "Perché la scheda è segreta", "Per velocizzare il caricamento"], 0, "Altrimenti può cambiare modello e impronta insieme.")),
 (2, ("Cambiando la chiave segreta, che cosa succede ai pseudonimi?", ["Cambiano, perché dipendono dalla chiave", "Restano uguali", "Diventano nomi veri", "Spariscono dal log"], 0, "Il codice è calcolato con la chiave.")),
 (2, ("Quale limite protegge il sistema dal consumo eccessivo di risorse?", ["Dimensione massima del file e numero massimo di righe", "Un nome più lungo del file", "Un colore diverso del terminale", "Una soglia più bassa"], 0, "Un file enorme può bloccare il sistema.")),
]

EXTRA[10] = [
 (0, ("Quali sono le sei domande della scheda del sistema?", ["Scopo, dati, modello, prestazioni, limiti noti, manutenzione", "Nome, cognome, indirizzo, telefono, email, età", "Hardware, software, rete, cavi, schermo, tastiera", "Solo la versione"], 0, "Rispondono a ciò che serve a chi arriva dopo.")),
 (0, ("Chi è responsabile di un sistema di rilevamento basato sul ML?", ["Chi lo ha scelto, configurato e messo in produzione", "Il modello", "Nessuno", "Il SIEM"], 0, "Il modello non è mai responsabile.")),
 (0, ("Vero o falso? Le decisioni gravi, come bloccare un account, le prende il modello da solo.", False, "Gli alert aiutano le persone: la decisione grave resta a una persona.")),
 (1, ("Che cos'è un limite noto?", ["Una situazione in cui il sistema è inaffidabile, dichiarata in anticipo", "Un limite di velocità", "Un limite del file", "Un tipo di attacco"], 0, "Per esempio: il modello conosce solo la forza bruta.")),
 (1, ("Quanto deve essere lunga la documentazione secondo il capitolo?", ["Bastano due pagine, scritte quando hai ancora tutto in testa", "Almeno cento pagine", "Nessuna", "Solo un titolo"], 0, "Poco, ma chiaro e scritto subito.")),
 (1, ("Che cosa fa la pipeline del progetto finale con le righe sbagliate?", ["Le scarta, le mette in quarantena e continua", "Si ferma sempre", "Le corregge in silenzio", "Le invia al SIEM"], 0, "Nel terzo esperimento il riepilogo mostra le righe scartate.")),
 (1, ("Vero o falso? Un sistema senza documentazione è un sistema che nessuno osa toccare.", True, "Chi subentra non sa perché sono state fatte certe scelte.")),
 (2, ("Che cosa mostra il riepilogo della pipeline sui dati con deriva?", ["Più alert e le feature in deriva", "Nessun alert", "Un errore di schema", "Il rollback automatico"], 0, "Il sistema segnala che il mondo è cambiato.")),
 (2, ("Un modello conosce solo la forza bruta. Quale descrizione è onesta?", ["Rilevatore di tentativi di forza bruta, con limiti dichiarati", "Rilevatore di tutti gli attacchi", "Sistema infallibile", "Sostituto dell'analista"], 0, "Dichiarare i limiti fa parte della responsabilità.")),
 (2, ("Quale tra queste è la miglior prova generale del progetto finale?", ["Simulare una settimana scegliendo i file e annotando riepilogo e decisione", "Eseguire una sola volta il file normale", "Cancellare i file sporchi", "Saltare la scheda del sistema"], 0, "Si mettono alla prova tutti e tre gli scenari e le decisioni che ne seguono.")),
]
