import json, sys
reg = json.load(open("registro.json"))
def promuovi(v): reg["precedente"], reg["attivo"] = reg["attivo"], v
def rollback():
    if not reg["precedente"]: raise SystemExit("Nessuna versione precedente.")
    reg["attivo"], reg["precedente"] = reg["precedente"], reg["attivo"]
cmd = sys.argv[1]
promuovi(sys.argv[2]) if cmd == "promuovi" else rollback()
json.dump(reg, open("registro.json", "w"))
print("Registro:", reg)
