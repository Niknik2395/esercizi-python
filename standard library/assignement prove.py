from datetime import datetime

def inserisci_alunno():
    print("=== Inserimento nuovo alunno ===")
    
    nome = input("Nome: ")
    cognome = input("Cognome: ")
    email = input("Email: ")
    matricola = input("Numero di matricola: ")
    
    data_creazione = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    alunno = {
        "nome": nome,
        "cognome": cognome,
        "email": email,
        "matricola": matricola,
        "data_creazione": data_creazione
    }
    
    print("\n✔ Alunno inserito correttamente!")
    print(f"Nome: {nome} {cognome}")
    print(f"Email: {email}")
    print(f"Matricola: {matricola}")
    print(f"Data creazione: {data_creazione}")
    
    return alunno

# Esempio di utilizzo:
alunni = []
alunni.append(inserisci_alunno())
