resultat = []

# 2701 car la fin du range est exclue
for n in range(1500, 2701):
    if n % 7 == 0 and n % 5 == 0:
        resultat.append(str(n))

print(",".join(resultat))
