karakterer = {"Per": 5, "Kari": 4, "Ola": 6}

with open("karakterer.txt", "w") as fil:
    for elev, karakter in karakterer.items():
        fil.write(f"{elev}: {karakter}\n")

print("\nInnhold i karakterer.txt:")
karakterer_lest = {}
with open("karakterer.txt", "r") as fil:
    for linje in fil:
        elev, karakter = linje.strip().split(": ")
        karakterer_lest[elev] = int(karakter)
        print(f"{elev} → {karakter}")

if karakterer_lest:
    snitt = sum(karakterer_lest.values()) / len(karakterer_lest)
    print(f"Gjennomsnittskarakter: {snitt:.2f}")
