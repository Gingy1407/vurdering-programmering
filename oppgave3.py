def gjennomsnitt(liste):
    if len(liste) == 0:
        return None  
    return sum(liste) / len(liste)


lister = [[1, 2, 3], [10, 20, 30, 40], []]

for l in lister:
    resultat = gjennomsnitt(l)
    if resultat is None:
        print(f"Lista {l} er tom, kan ikke beregne gjennomsnitt.")
    else:
        print(f"Lista {l} → gjennomsnitt: {resultat}")