
alder = int(input("Skriv inn alderen din: "))

if alder < 12:
    pris = 80
elif alder <= 17:
    pris = 100
else:
    pris = 140

print(f"Billettprisen er {pris} kr.")
