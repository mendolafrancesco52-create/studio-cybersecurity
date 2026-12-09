import hmac, hashlib, os
SEGRETO = os.environ.get("SEGRETO_LOG", "solo-per-il-laboratorio").encode()

def pseudonimo(account):
    """Stesso account -> stesso codice; senza il segreto non si risale al nome."""
    return hmac.new(SEGRETO, account.encode(), hashlib.sha256).hexdigest()[:12]

for a in ("mario.rossi", "mario.rossi", "anna.bianchi"):
    print(a, "->", pseudonimo(a))
