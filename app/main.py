from fastapi import FastAPI, HTTPException, Body
from typing import Any
from model import predict, preprocess
from database import save_prediction
app = FastAPI()


@app.post("/predict")
async def do_predict(input: Any = Body(...)): #Indica che l'input va preso dal body della richiesta
    # Distingue il caso singolo dal batch per restituire il formato corretto (vedi 2.2)
    if isinstance(input, list):
        # è un batch
        if len(input)>1000:
            raise HTTPException(status_code=400, detail="Batch deve essere <= 1000") #Solleva eccezione in caso di errore
        df = preprocess(input)
        results = predict(df)
    else:
        #singola richiesta
        df = preprocess([input]) #convertiamo in una lista comunque in quanto preprocess accetta una lista
        results = predict(df)[0]
    save_prediction(input_data=input, output_data=results)
    return results