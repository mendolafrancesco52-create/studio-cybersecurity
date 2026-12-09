## Appendice: Riepilogo di filtri e comandi

**Filtri di visualizzazione di Wireshark**

- `ip.addr == 1.2.3.4`: traffico da o verso un indirizzo;
- `ip.src == ...` e `ip.dst == ...`: solo origine o solo destinazione;
- `tcp.port == 443`, `udp.port == 53`: per porta;
- `dns`, `http`, `tls`, `arp`, `icmp`, `bootp`: per protocollo;
- `dns.flags.rcode != 0`: risposte DNS con errore;
- `tls.handshake.type == 1`: Client Hello TLS;
- `tcp.flags.syn == 1 and tcp.flags.ack == 0`: tentativi di connessione;
- `tcp.analysis.retransmission`: ritrasmissioni;
- `frame contains "testo"`: pacchetti con un testo;
- `and`, `or`, `not`: per combinare.

**Filtri di cattura (BPF) per tcpdump**

- `host 8.8.8.8`, `net 192.168.1.0/24`: per indirizzo o rete;
- `port 53`, `portrange 8000-8002`: per porta;
- `tcp`, `udp`, `icmp`, `arp`: per protocollo;
- `and`, `or`, `not`: per combinare.

**Comandi tcpdump**

- `sudo tcpdump -i eth0 -n`: cattura senza tradurre i nomi;
- `-c N`: si ferma dopo N pacchetti;
- `-w file.pcap -Z "$USER"`: salva in un file;
- `-r file.pcap`: legge un file;
- `-A`: mostra il contenuto in testo.

**Comandi tshark**

- `tshark -r file -Y "filtro"`: applica un filtro di visualizzazione;
- `tshark -r file -T fields -e campo`: estrae solo alcuni campi;
- `tshark -r file -q -z io,phs`: gerarchia dei protocolli;
- `tshark -r file -q -z conv,tcp`: conversazioni TCP;
- `tshark -G fields`: elenca i campi disponibili.

**Flag TCP in tcpdump**

- `[S]`: SYN; `[S.]`: SYN-ACK; `[.]`: ACK;
- `[P.]`: dati con conferma;
- `[F.]`: chiusura ordinata;
- `[R]` e `[R.]`: reset.

**Messaggi ICMP principali**

- tipo 8: richiesta di eco; tipo 0: risposta di eco;
- tipo 3: destinazione irraggiungibile;
- tipo 11: tempo superato (TTL esaurito).