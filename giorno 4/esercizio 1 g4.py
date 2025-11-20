età = int(input("Definisci la tua età: "))
if età < 6:
  print ("Bambino - Gratis")
elif 6 <= età < 12:
  print ("Bambino - 5$")
elif 12 <= età < 65:
  print ("Adulto - 10$")
else:
   print ("Anziano - 6$")