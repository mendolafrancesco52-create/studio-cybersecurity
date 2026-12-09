## Appendice: Cosa usare e cosa evitare

**Da usare**

- **Hash**: SHA-256, SHA-512, SHA-3, BLAKE2.
- **Password**: Argon2, scrypt, bcrypt, PBKDF2 con salt.
- **Simmetrica**: AES-GCM, ChaCha20-Poly1305.
- **Scambio chiavi**: ECDHE (X25519).
- **Firme**: Ed25519, ECDSA, RSA con almeno 2048 bit.
- **Trasporto**: TLS 1.3 (o 1.2 ben configurato).
- **Casualità**: `secrets`, `os.urandom`.

**Da evitare**

- MD5 e SHA-1 per la sicurezza; DES, 3DES, RC4; ECB; RSA sotto 2048 bit.
- SSL, TLS 1.0 e 1.1.
- Algoritmi inventati e chiavi nel codice.
- `random` per valori di sicurezza.
- Disattivare la verifica dei certificati.

## Appendice: Glossario

- **AEAD**: cifratura che include verifica di integrità (per esempio AES-GCM).
- **AES**: standard di cifratura simmetrica.
- **CA**: autorità di certificazione.
- **Certificato X.509**: documento che lega una chiave pubblica a un'identità.
- **Chiave pubblica / privata**: coppia di chiavi della cifratura asimmetrica.
- **Diffie-Hellman**: protocollo per concordare una chiave segreta in pubblico.
- **ECC**: crittografia a curve ellittiche.
- **Forward secrecy**: le sessioni passate restano protette se una chiave viene rubata.
- **Hash**: impronta di lunghezza fissa di un dato.
- **HMAC**: codice di autenticazione con hash e chiave segreta.
- **KDF**: funzione di derivazione di chiavi da password.
- **Nonce**: numero usato una sola volta.
- **PKI**: infrastruttura che gestisce certificati e fiducia.
- **Salt**: valore casuale aggiunto alle password prima dell'hash.
- **TLS**: protocollo che protegge HTTPS e altri servizi.
- **Firma digitale**: prova di origine e integrità con la chiave privata.