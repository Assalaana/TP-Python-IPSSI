# EXERCICE 5 : MEDIANE
# Demander trois nombres et afficher la médiane.

nombre1 = float(input("Premier nombre : "))
nombre2 = float(input("Deuxième nombre : "))
nombre3 = float(input("Troisième nombre : "))

nombres = [nombre1, nombre2, nombre3]

nombres.sort()

print("Médiane des trois nombres :")
print(nombres[1])
