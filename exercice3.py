# EXERCICE 3 : PAIRS ET IMPAIRS
# Compter les nombres pairs et impairs.

nombres = (1, 2, 3, 4, 5, 6, 7, 8, 9)

pairs = 0
impairs = 0

for nombre in nombres:
    if nombre % 2 == 0:
        pairs += 1
    else:
        impairs += 1

print("Nombre de nombres pairs :", pairs)
print("Nombre de nombres impairs :", impairs)
