## Appendice: Eventi Windows da ricordare

- 4624 accesso riuscito; 4625 accesso fallito; 4634 / 4647 disconnessione.
- 4648 credenziali esplicite; 4672 privilegi speciali.
- 4688 creazione di processo; 4697 / 7045 nuovo servizio; 4698 nuova attività pianificata.
- 4720 nuovo utente; 4724 reimpostazione password; 4740 blocco account.
- 4728 / 4732 / 4756 aggiunta a gruppo.
- 4768 richiesta TGT; 4769 richiesta ticket di servizio; 4771 preautenticazione fallita; 4776 NTLM.
- 1102 cancellazione del registro di Sicurezza; 104 cancellazione del registro Sistema.
- 4104 PowerShell Script Block.
- Sysmon: 1 processo, 3 rete, 7 modulo, 11 file, 13 registro, 22 DNS.

## Appendice: Tipi di accesso

- 2 interattivo; 3 di rete; 4 batch; 5 servizio; 7 sblocco; 10 Remote Desktop; 11 con credenziali in cache.

## Appendice: Glossario

- **Active Directory (AD)**: servizio Microsoft per identità e accessi in una rete aziendale.
- **Controller di dominio (DC)**: server che autentica gli utenti e custodisce AD.
- **Dominio / foresta**: unità amministrative di AD.
- **gMSA**: account di servizio con password gestita automaticamente.
- **GPO**: criteri di gruppo.
- **Kerberos**: protocollo di autenticazione basato su ticket.
- **KDC**: servizio di Kerberos sul controller di dominio.
- **LAPS**: gestione della password dell'amministratore locale, unica per ogni computer.
- **NTLM**: protocollo di autenticazione più vecchio, con debolezze note.
- **OU**: unità organizzativa.
- **Registro di sistema (Registry)**: database di impostazioni di Windows.
- **SID**: identificativo univoco di utenti e gruppi.
- **SPN**: nome con cui un servizio è identificato in Kerberos.
- **Sysmon**: strumento Sysinternals per eventi dettagliati.
- **Tiering**: modello a livelli per separare l'amministrazione.
- **UAC**: controllo dell'account utente.