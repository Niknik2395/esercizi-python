nome = input("Inserisci il tuo nome: ")
colore = input("Inserisci il tuo colore preferito: ")
animale = input("Inserisci il tuo animale preferito: ")
sport = input("Inserisci il tuo sport preferito: ")
dati_utente = {
    "nome": nome,
    "colore_preferito": colore,
    "animale_preferito": animale,
    "sport_preferito": sport
}
print("Dati inseriti nel dizionario:")
print(dati_utente)
print(f"Ciao {nome}! Il tuo colore preferito è {colore}, ami gli {animale} e ti piace praticare {sport}.")