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
