## Appendice: Checklist per un'applicazione

**LLM**

- Nessun segreto nel prompt di sistema.
- Le azioni sensibili richiedono l'intento esplicito dell'utente.
- Le azioni verso l'esterno sono limitate da una lista di destinazioni ammesse.
- Le azioni irreversibili richiedono la conferma di una persona.
- Gli strumenti hanno il minimo privilegio.
- I permessi dell'utente vengono controllati prima di leggere dati.
- L'output del modello è trattato come input non fidato (query parametrizzate, escape, validazione).
- Le risposte e i log sono ripuliti da segreti e dati personali.
- I dati di addestramento hanno provenienza, accessi e impronte controllati.
- I modelli scaricati vengono verificati e non caricati da file non fidati.
- Ci sono limiti di richieste, lunghezza e costi.
- Esiste un banco di prova ripetibile e un processo per aggiungere nuovi scenari.
- Il sistema è monitorato e il modello viene riaddestrato con regolarità.

## Appendice: Rischi OWASP e capitoli

- **Iniezione di prompt**: capitoli 3 e 4.
- **Divulgazione di informazioni sensibili**: capitolo 5.
- **Catena di fornitura**: capitolo 9.
- **Avvelenamento di dati e modelli**: capitolo 7.
- **Gestione impropria dell'output**: capitolo 6.
- **Agenzia eccessiva**: capitolo 4.
- **Fuga del prompt di sistema**: capitoli 3 e 5.
- **Debolezze di vettori e embedding**: capitolo 9 (cenni).
- **Disinformazione**: capitolo 9 (cenni).
- **Consumo illimitato**: capitolo 9.

L'elenco ufficiale può cambiare: verifica sempre la versione corrente sul sito OWASP.

## Appendice: Glossario

- **Addestramento avversario**: riaddestrare un modello con esempi costruiti per ingannarlo.
- **Agenzia eccessiva**: dare a un assistente più poteri del necessario.
- **Allowlist**: lista di ciò che è ammesso; il resto è vietato.
- **Avvelenamento dei dati**: manipolazione dei dati di addestramento.
- **Catena di fornitura**: l'insieme di librerie, modelli e dati da cui dipende un sistema.
- **Evasione**: comportarsi in modo da sfuggire a un rilevatore.
- **Hash**: impronta di un file; cambia se il file cambia.
- **Iniezione di prompt**: istruzioni nascoste nel testo che il modello legge.
- **Minimo privilegio**: dare solo i permessi necessari.
- **Pickle**: formato Python che può eseguire codice al caricamento.
- **Redazione**: cancellare dati sensibili da un testo.
- **Threat model**: descrizione delle minacce, degli impatti e delle difese di un sistema.