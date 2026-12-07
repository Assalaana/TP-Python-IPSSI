
from pathlib import Path

# Création du dossier principal
dossier = Path(__file__).parent / "Mes_Exercices_Python"
dossier.mkdir(exist_ok=True)

# Contenu de chaque exercice
exercices = {

    "exercice2.py": """
# EXERCICE 2 : DIVISIBLES
# Afficher les nombres entre 1500 et 2700
# divisibles par 7 et multiples de 5.

nombres = []

for nombre in range(1500, 2701):
    if nombre % 7 == 0 and nombre % 5 == 0:
        nombres.append(str(nombre))

print(", ".join(nombres))
""",

    "exercice3.py": """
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
""",

    "exercice4.py": """
# EXERCICE 4 : FIZZBUZZ
# Afficher les nombres de 1 à 50.

for nombre in range(1, 51):
    if nombre % 3 == 0 and nombre % 5 == 0:
        print("FizzBuzz")
    elif nombre % 3 == 0:
        print("Fizz")
    elif nombre % 5 == 0:
        print("Buzz")
    else:
        print(nombre)
""",

    "exercice5.py": """
# EXERCICE 5 : MEDIANE
# Demander trois nombres et afficher la médiane.

nombre1 = float(input("Premier nombre : "))
nombre2 = float(input("Deuxième nombre : "))
nombre3 = float(input("Troisième nombre : "))

nombres = [nombre1, nombre2, nombre3]

nombres.sort()

print("Médiane des trois nombres :")
print(nombres[1])
""",

    "exercice6.py": """
# EXERCICE 6 : TEMPERATURES
# Convertir Celsius en Fahrenheit ou Fahrenheit en Celsius.

temperature = input(
    "Température à convertir (ex. 45F, 102C) : "
).strip()

valeur = float(temperature[:-1])
unite = temperature[-1].upper()

if unite == "F":
    celsius = (valeur - 32) * 5 / 9
    print("La température en Celsius est de",
          round(celsius), "degrés.")

elif unite == "C":
    fahrenheit = valeur * 9 / 5 + 32
    print("La température en Fahrenheit est de",
          round(fahrenheit), "degrés.")

else:
    print("Unité invalide. Utilisez C ou F.")
""",

    "exercice7.py": """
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
""",

    "exercice8.py": """
# EXERCICE 8 : TOUS DIFFERENTS
# Vérifier si tous les nombres sont différents.

def tous_differents(nombres):
    return len(nombres) == len(set(nombres))


print(tous_differents([1, 5, 7, 9]))
print(tous_differents([2, 4, 5, 5, 7, 9]))
"""
}

# Création automatique des fichiers
for nom_fichier, contenu in exercices.items():
    chemin = dossier / nom_fichier
    chemin.write_text(contenu.strip() + "\n", encoding="utf-8")
    print("Fichier créé :", nom_fichier)

print("\nTous les exercices ont été créés avec succès !")
print("Emplacement :", dossier)

