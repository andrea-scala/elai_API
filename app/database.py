from pymongo import MongoClient
import os
from datetime import datetime
URI_STRING = os.getenv("URI_STRING", "mongodb://localhost:27017/")
client = MongoClient(URI_STRING) #La connessione avviene a livello di modulo in modo da essere eseguita una sola volta
db = client["elai_db"]
collection = db["predictions"]

def save_prediction(input_data, output_data):
    timestamp = datetime.now()
    data = {"timestamp":timestamp, "input_data": input_data, "output_data": output_data}
    collection.insert_one(data) #Si è preferito usare insert_one in modo che ogni richiesta genera una sola operazione insert_one sul database, indipendentemente dal numero di record nel batch. I campi timestamp, input_data e output_data sono presenti in ogni documento come richiesto dalle specifiche
    