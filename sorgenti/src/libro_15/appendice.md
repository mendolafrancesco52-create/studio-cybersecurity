## Appendice: Scheda scikit-learn

- Divisione: `train_test_split(X, y, test_size=0.25, stratify=y,`

```
   random_state=42)
```

- Modello: `modello = RandomForestClassifier(random_state=42)`
- Addestramento: `modello.fit(X_tr, y_tr)`
- Previsione: `modello.predict(X_te)`
- Probabilità: `modello.predict_proba(X_te)[:, 1]`
- Rapporto: `classification_report(y_te, previsti)`
- Matrice: `confusion_matrix(y_te, previsti)`
- Misure: `precision_score`, `recall_score`, `f1_score`
- Validazione incrociata: `cross_val_score(modello, X, y, cv=cv,`

```
   scoring="recall")
```

- Anomalie: `IsolationForest(contamination=0.06).fit(X)`
- Pipeline: `make_pipeline(StandardScaler(), LogisticRegression())`

## Appendice: Errori comuni e rimedi

- **ModuleNotFoundError: sklearn**: installa `scikit-learn` nell'ambiente attivo.
- **ValueError: could not convert string to float**: una feature contiene testo.
- **Accuratezza altissima e richiamo zero**: classi sbilanciate; guarda precisione e richiamo, non l'accuratezza.
- **Risultati perfetti**: sospetta una perdita di informazioni (leakage) o un dataset troppo facile.
- **Risultati diversi dal libro**: versioni diverse o seme diverso.
- **Il modello va bene nel test e male nel mondo reale**: deriva, o test non nel tempo.

## Appendice: Glossario

- **Addestramento (train)**: dati da cui il modello impara.
- **Baseline**: risultato di una strategia banale, con cui confrontare il modello.
- **Classificazione**: prevedere un'etichetta, per esempio normale o attacco.
- **Data leakage**: informazioni del test che finiscono nell'addestramento.
- **Deriva (drift)**: cambiamento dei dati nel tempo che peggiora il modello.
- **Etichetta**: la risposta corretta di un esempio.
- **F1**: media che bilancia precisione e richiamo.
- **Falso negativo**: attacco non segnalato.
- **Falso positivo**: falso allarme.
- **Feature**: colonna numerica che descrive un esempio.
- **Isolation forest**: modello non supervisionato che isola i punti insoliti.
- **Overfitting**: il modello impara a memoria i dati di addestramento e generalizza male.
- **Precisione**: quota degli avvisi che erano veri attacchi.
- **Richiamo**: quota degli attacchi trovati.
- **Soglia**: valore di probabilità oltre il quale si segnala un avviso.
- **Test (prova)**: dati nascosti usati solo per misurare.