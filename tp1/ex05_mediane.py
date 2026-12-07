# input() renvoie toujours du texte, donc on convertit
a = int(input("Premier nombre : "))
b = int(input("Deuxième nombre : "))
c = int(input("Troisième nombre : "))

# la médiane est le nombre qui se trouve entre les deux autres
if (a >= b and a <= c) or (a >= c and a <= b):
    mediane = a
elif (b >= a and b <= c) or (b >= c and b <= a):
    mediane = b
else:
    mediane = c

print("Médiane des trois nombres :")
print(mediane)
