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
