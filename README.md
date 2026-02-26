# API Propensione all'Acquisto

## Descrizione
Realizzazione di  una API ad alte performance per la messa in produzione di un modello predittivo (classificazione propensione all'acquisto)

## Struttura del progetto
```
project/
├── app/
│   ├── main.py
│   ├── model.py
│   ├── database.py
│   ├── test_main.py
│   ├── requirements.txt
│   ├── model.pkl
├── Dockerfile
├── docker-compose.yml
└── README.md
```

## Scelte implementative

### Preprocessing
La pipeline di preprocessing replica esattamente quanto descritto nell'Allegato A:
- `nome` → eliminato (drop) perché ad alta cardinalità e con rischio overfitting
- `eta` → passato invariato al modello
- `cliente_attivo` → binarizzazione: "SI" → 1, tutto il resto (NO, null, altri valori) → 0, rinominata in `cliente_attivo_bin`. Tale rinomina non era specificata nel documento ma il modello si aspettava una feature con questo nome

### Caricamento del modello
Il modello viene caricato una sola volta all'avvio dell'applicazione, a livello di modulo in `model.py`. Questo evita di ricaricare il file pickle ad ogni richiesta, garantendo performance ottimali.

### Soglia di decisione (Threshold)
La soglia standard di 0.5 non è adatta per questo modello per i seguenti motivi:
- Il dataset di training è fortemente sbilanciato con un conversion rate del 10%. Ciò significa che in fase di training ha imparato più da esempi negativi (Non acquisto) che positivi.
- Di conseguenza, il modello tende ad assegnare probabilità generalmente basse a tutti i clienti

La soglia scelta è **0.15**. Non avendo a disposizione una "verità" e quindi il dataset di training, non è stato possibile utilizzare una metrica precisa per scegliere tale soglia. Di conseguenza si è ragionato in questo modo: se il modello assegna una probabilità superiore alla frequenza naturale di acquisto, il cliente è "più probabile della media" e viene classificato come OK. La soglia scelta da maggiore importanza ai falsi positivi che ai falsi negativi (clienti papabili che vengono etichettati con la classe negativa)

### Database
Ogni richiesta genera una sola operazione `insert_one` su MongoDB, indipendentemente dal numero di record nel batch. In particolare, per le chiamate batch la scelta di usare `insert_one` con un singolo documento che contiene l'intera richiesta, invece di insert_many con un documento per record, è motivata dal fatto che il documento richiede di salvare lo storico delle richieste, non lo storico delle singole predizioni.

### Connessione MongoDB
La connessione viene istanziata una sola volta a livello di modulo.

## Come lanciare l'applicativo

### Prerequisiti
- Docker
- Docker Compose

### Avvio
```bash
docker-compose up --build
```

L'API sarà disponibile su `http://localhost:5000`.

## Come testare

### Caso singolo
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"nome": "Mario", "eta": 30, "cliente_attivo": "SI"}'
```

### Caso batch
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '[{"nome": "A", "eta": 20, "cliente_attivo": "NO"}, {"nome": "B", "eta": 50, "cliente_attivo": "SI"}]'
```

### Test automatici
```bash
pytest test_main.py -v
```