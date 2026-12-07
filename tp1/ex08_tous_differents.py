def tous_differents(nombres):
    """Renvoie True si tous les nombres de la liste sont différents."""
    # set() retire les doublons : si la taille change, il y avait un doublon
    return len(set(nombres)) == len(nombres)


print(tous_differents([1, 5, 7, 9]))
print(tous_differents([2, 4, 5, 5, 7, 9]))
