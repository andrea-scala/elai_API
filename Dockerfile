# Questo file serve a creare l'immagine Docker dell'applicazione. 
# Partendo da un ambiente Python , copia il codice dell'applicazione, installa le dipendenze e definisce il comando per avviare il server FastAPI sulla porta 5000 come descritto nelle specifiche (vedi 3.1).
FROM python:3.11
#Imposta la directory di lavoro dentro il container
WORKDIR /app 
# Copia il contenuto della directory app/ dentro /app nel container
COPY app/ .
# Installa le dipendenze. Queste sono state ottenute a partire dal virtualenv creato.
RUN pip install -r requirements.txt
# Avvia il server FastAPI sulla porta 5000 come richiesto dalle specifiche (vedi sempre 3.1)
CMD ["fastapi", "run", "main.py", "--port", "5000"]