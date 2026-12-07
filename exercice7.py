# EXERCICE 7 : LETTRES ET CHIFFRES
# Compter les lettres et les chiffres d'une chaîne.

chaine = input("Saisissez une chaîne : ")

lettres = 0
chiffres = 0

for caractere in chaine:
    if caractere.isalpha():
        lettres += 1
    elif caractere.isdigit():
        chiffres += 1

print("Lettres", lettres)
print("Chiffres", chiffres)
