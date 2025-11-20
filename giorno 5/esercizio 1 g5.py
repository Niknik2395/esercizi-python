Dizionario = {
"Nome" : "Marco",
"Età" : "28",
"Citta" : "Milano",
"Professione" : "Ingegnere"
} 
print (Dizionario)
chiave = input("Che informazione vuoi visualizzare? (Nome, Età, Città, Professione)")
if chiave in Dizionario:
    print (Dizionario[chiave])
else:
    print ("Informazione non trovata")