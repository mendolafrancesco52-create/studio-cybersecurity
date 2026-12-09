## Appendice: Comandi e percorsi utili

- Server: `/var/ossec/logs/ossec.log` (log del manager); `/var/ossec/etc/rules/local_rules.xml` (regole personalizzate); `/var/ossec/bin/wazuh-logtest` (prova delle righe).
- Agente Linux: `/var/ossec/etc/ossec.conf` (configurazione); `sudo systemctl status` `wazuh-agent`.
- Servizi del server: `wazuh-manager`, `wazuh-indexer`, `wazuh-dashboard`.
- I comandi precisi di installazione vanno sempre copiati dalla documentazione ufficiale della versione in uso.

## Appendice: Glossario

- **Agente**: programma sul sistema monitorato che invia i log.
- **Decoder**: estrae i campi da una riga di log.
- **ECS**: schema di campi comuni per i log (Elastic).
- **FIM**: controllo dell'integrità dei file.
- **Falso positivo**: avviso su un evento non malevolo.
- **Manager**: componente di Wazuh che applica le regole e genera gli avvisi.
- **Normalizzazione**: trasformare log diversi in campi comuni.
- **Precisione**: percentuale di avvisi veri sul totale.
- **SCA**: valutazione della configurazione rispetto a linee guida.
- **Sigma**: formato aperto per regole di rilevamento.
- **SIEM**: piattaforma di raccolta, correlazione e avviso.
- **Taratura**: miglioramento continuo di regole e fonti.
- **Triage**: valutazione rapida e ordinata di un avviso.