import pickle
import pandas as pd

soglia = 0.15 #Motivata dal fatto che con una soglia di 0.5 si rischiano falsi negativi con probabilità di 0.30-0.49. Abbassando tale valore si fa in modo che valori di probabilità non troppo alti vengano comunque considerati positivi.
#Immagino che in una situazione di marketing come questa, sia preferibile un falso positivo piuttosto che un falso negativo (perdita di un cliente)
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

def preprocess(input_list):
    """
    Questa funzione prende in input una lista di oggetti nella forma: {"nome": "Mario", "eta": 30, "cliente_attivo": "SI"}
    Utilizza DataFrame perchè il modello si aspetta un DataFrame e inoltre evita di farci iterare esplicitamente su ogni elemento della lista
    """
    df = pd.DataFrame(input_list) #Crea un DataFrame a partire dalla lista di oggetti
    df["cliente_attivo_bin"] = (df["cliente_attivo"] == "SI").astype(int) #Assegno a cliente_attivo_bin il risultato del confronto (bool) e successivamente lo converto in intero. 
    df = df.drop(columns=["nome","cliente_attivo"]) #Utilizza drop per eliminare la colonna nome e la colonna cliente_attivo, ormai sostituita da cliente_attivo_bin
    return df

def predict(input_dataframe):
    """
    Questa funzione prende in input un dataframe preprocessato e calcola le probabilità di ogni classe.
    """
    predictions = model.predict_proba(input_dataframe) #Ottengo le probabilità delle due classi a partire dal dataframe di input
    results = []
    for prediction in predictions:
        # print(prediction)
        probability = prediction[1] #Prendo prediction[1] in quanto corrisponde alla classe "acquista"
        label = "OK" if probability >= soglia else "NO_ACQUISTO" #Confronto la probabilità con la soglia e assegno una label sulla base di essa
        results.append({"probability": probability, "label": label})
    return results

if __name__ == "__main__":
    d = [{"nome": "Mario", "eta": 30, "cliente_attivo": "SI"}]
    df = preprocess(d)
    print(df)


