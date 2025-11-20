import os
import json

cartella = "miei_dati"

if not os.path.exists(cartella):
    os.makedirs(cartella)
    print("Cartella 'miei_dati' creata.")
else:
    print("La cartella 'miei_dati' esiste già.")

percorso_file = os.path.join(cartella, "dati.json")

contenuto = {
    "nome": "Luca Rossi",
    "corso": "Web developer",
    "anno": 2025
}

with open(percorso_file, "w", encoding="utf-8") as f:
    json.dump(contenuto, f, indent=4, ensure_ascii=False)

print(f"File '{percorso_file}' creato e salvato con successo.")