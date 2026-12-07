saisie = input("Température à convertir (ex. 45F, 102C) : ")
saisie = saisie.strip()

# la dernière lettre donne l'unité, le reste est le nombre
unite = saisie[-1].upper()
degres = float(saisie[:-1])

if unite == "F":
    celsius = (degres - 32) * 5 / 9
    print(f"La température en Celsius est de {round(celsius)} degrés.")
elif unite == "C":
    fahrenheit = degres * 9 / 5 + 32
    print(f"La température en Fahrenheit est de {round(fahrenheit)} degrés.")
else:
    print("Unité inconnue : terminez par C ou F.")
