# Studio Cybersecurity

Piattaforma di studio interattiva, in italiano, per imparare la cybersecurity da zero.
Quattro sezioni: **Lezioni** (teoria), **Quiz** (risposta multipla e vero/falso, con ripasso a intervalli), **Esercitazioni** (pratica passo passo, solo al computer) e **Glossario** (i termini di ogni lezione).

Contenuti attuali: **Libro 1 – Reti** (10 capitoli).

- `index.html`: la piattaforma.
- `content/libro1.json`: i contenuti del Libro 1, generati da `sorgenti/build.py`.
- `sorgenti/`: testo del libro (`src/libro1.md`), quiz e flashcard (`extra_libro1.py`).

I progressi sono salvati nel browser del dispositivo (localStorage).

Regola d'oro: esercizi solo sul tuo computer, sulla tua macchina virtuale, su piattaforme di allenamento o su sistemi autorizzati per iscritto.


## Versione unica
La versione ufficiale è l'artifact su Claude (una sola pagina che si adatta a telefono e computer; i progressi si salvano nel tuo account). Questo repository è la copia di sicurezza del codice e dei contenuti.

Il Libro 2 (Linux) è in content/libro2.json (sorgenti: sorgenti/build2.py, libro2_a.py, libro2_b.py, src/libro2.md). Dal selettore in alto a destra si sceglie il libro; il Libro 2 si apre solo dopo aver superato tutti i quiz del Libro 1 (percorso).
