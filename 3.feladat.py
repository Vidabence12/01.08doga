import random

homersekletek = []
for i in range(12):
    ho = random.randint(-20, 40)
    homersekletek.append(ho)

hónapok = ["január", "február", "március", "április", "május", "június", 
           "július", "augusztus", "szeptember", "október", "november", "december"]

print("12 hónap átlaghőmérsékletei:")
for i in range(12):
    print(hónapok[i], ":", homersekletek[i], "°C")
print()

fagyos_db = 0
for h in homersekletek:
    if h < 0:
        fagyos_db += 1

print("1. Fagyos hónapok száma:", fagyos_db)
print()

osszeg = sum(homersekletek)
atlag = osszeg / len(homersekletek)
print("2. Átlaghőmérséklet:", round(atlag, 1), "°C")
print()

maximum = max(homersekletek)
minimum = min(homersekletek)

max_index = homersekletek.index(maximum)
min_index = homersekletek.index(minimum)

max_honap = hónapok[max_index]
min_honap = hónapok[min_index]

print("3. Legmelegebb hónap:", max_honap, "-", maximum, "°C")
print("   Leghidegebb hónap:", min_honap, "-", minimum, "°C")
print()

print("4. Hőség:")
volt_hoseg = False
for i in range(12):
    if homersekletek[i] > 30:
        print("   Hőség volt ebben a hónapban!", hónapok[i], "-", homersekletek[i], "°C")
        volt_hoseg = True

if not volt_hoseg:
    print("   Nem volt 30 °C feletti hőmérséklet.")

    
