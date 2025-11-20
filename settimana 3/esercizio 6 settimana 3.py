def numeri_superiori(lista, minimo):
    risultato = []
    for numero in lista:
        if numero > minimo: 
            risultato.append (numero)
    return risultato    
lista = [1, 5, 3, 8, 2, 9, 4]
print (numeri_superiori(lista, 3))
print (numeri_superiori(lista, 7))
print (numeri_superiori(lista, 10)) 