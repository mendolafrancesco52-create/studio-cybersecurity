## Appendice: Lista di controllo per

**un'applicazione web**

**Input e output**

- Tutto ciò che arriva dal client è considerato non fidato.
- Query al database parametrizzate; nessun testo incollato nelle query.
- Comandi di sistema evitati o eseguiti con argomenti separati, con input validato.
- Output codificato per il contesto; template con codifica automatica attiva.
- Contenuto HTML dell'utente, se ammesso, ripulito con una libreria apposita.

**Autenticazione e sessioni**

- Password con hash lento e salt (Argon2, scrypt, bcrypt).
- Limiti ai tentativi di accesso e MFA disponibile.
- Messaggi di errore uniformi; recupero della password con codice monouso a scadenza.
- Nuovo identificativo di sessione dopo il login; logout che invalida la sessione sul server.
- Cookie con `Secure`, `HttpOnly` e `SameSite`.

**Autorizzazione**

- Nega per impostazione predefinita, controlla sul server a ogni richiesta.
- Verifica dell'appartenenza degli oggetti; elenco esplicito dei campi modificabili.
- Protezione CSRF attiva; nessuna modifica di dati con GET.
- Nessuna richiesta del server verso indirizzi forniti dall'utente senza allowlist.

**Configurazione e crittografia**

- HTTPS ovunque, HSTS, TLS moderno, certificati rinnovati.
- Intestazioni di sicurezza: CSP, `nosniff`, protezione dal clickjacking, Referrer-Policy.
- Modalità di debug spenta in produzione; errori generici all'utente.
- Segreti fuori dal codice, ruotati se esposti; ambienti separati.
- Dati sensibili cifrati a riposo; raccolta dei dati ridotta al minimo.

**Dipendenze, errori e log**

- Elenco delle dipendenze con versioni fissate; controllo periodico (`pip-audit`, `npm audit`).
- Nessuna deserializzazione di dati non fidati.

- Fallire in modo chiuso; gestione degli errori centralizzata.
- Log di accessi, rifiuti e anomalie, senza segreti; allarmi su eventi critici.

**Processo**

- Modello di minaccia in fase di progetto; requisiti di sicurezza scritti.
- SAST, SCA e DAST nel processo automatico; revisione del codice.
- Contatto di sicurezza pubblicato e processo per le segnalazioni.

## Appendice: Glossario

- **ASVS**: standard OWASP con i requisiti di verifica per la sicurezza delle applicazioni.
- **BOLA / IDOR**: accesso a oggetti altrui senza controllo di appartenenza.
- **CORS**: meccanismo con cui un server consente ad altre origini di leggere le sue risposte.
- **CSP**: intestazione che limita da dove si possono caricare le risorse di una pagina.
- **CSRF**: richiesta non voluta inviata dal browser della vittima sfruttando il cookie di sessione.
- **DAST**: test dinamico di un'applicazione in esecuzione.
- **HSTS**: intestazione che obbliga il browser a usare HTTPS.
- **Injection**: dati dell'utente interpretati come istruzioni da un interprete.
- **JWT**: token firmato con le informazioni dell'utente, usato spesso nelle API.
- **Mass assignment**: modifica di campi non previsti perché l'applicazione accetta tutto ciò che riceve.
- **OWASP**: comunità che produce risorse gratuite sulla sicurezza delle applicazioni.
- **Query parametrizzata**: query in cui il testo e i valori viaggiano separati.
- **SAST**: analisi statica del codice sorgente.
- **SBOM**: elenco di tutti i componenti di un software.
- **SCA**: analisi delle dipendenze alla ricerca di vulnerabilità note.
- **Session fixation**: uso di un identificativo di sessione scelto da altri.
- **SSRF**: il server visita un indirizzo scelto dall'utente, anche interno.
- **STRIDE**: schema per classificare le minacce (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege).
- **Supply chain**: l'insieme di dipendenze, strumenti e distribuzione da cui nasce un software.
- **XSS**: inserimento di codice in una pagina web tramite dati non codificati.