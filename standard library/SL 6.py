import os
import json

filename = "studenti.json"


if os.path.exists(filename):

    with open(filename, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            print("Contenuto di studenti.json:")
            print(data)
        except json.JSONDecodeError:
            print("Il file esiste ma è vuoto o non contiene JSON valido.")
else:
    
    with open(filename, "w", encoding="utf-8") as f:
        f.write("")  # file vuoto
    print("File studenti.json non trovato. Creato un nuovo file vuoto.")
