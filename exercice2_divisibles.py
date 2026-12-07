# EXERCICE 2 : DIVISIBLES
# Afficher les nombres entre 1500 et 2700
# divisibles par 7 et multiples de 5.

nombres = []

for nombre in range(1500, 2701):
    if nombre % 7 == 0 and nombre % 5 == 0:
        nombres.append(str(nombre))

print(", ".join(nombres))
