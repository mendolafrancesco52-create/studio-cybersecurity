from comune import genera
genera(3000, seed=1).to_csv("storico.csv", index=False)
genera(1000, seed=2).to_csv("nuovo.csv", index=False)
genera(1000, seed=3, deriva=1.0).to_csv("nuovo_derivato.csv", index=False)
print("File creati: storico.csv, nuovo.csv, nuovo_derivato.csv")
