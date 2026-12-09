import shutil
from servi import carica
shutil.copy("modello_v1.joblib", "copia_v1.joblib")
with open("modello_v1.joblib", "ab") as f:
    f.write(b"X")                      # simula una modifica del file
try:
    carica("v1")
except RuntimeError as e:
    print("Bloccato:", e)
shutil.copy("copia_v1.joblib", "modello_v1.joblib")   # ripristino
carica("v1"); print("Dopo il ripristino: modello caricato")
