Lkoltesek = ["1200", "1500", "0", "900", "1400", "3150", "0"]
napok = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]

költesek = []
for k in Lkoltesek:
    költesek.append(int(k))

print("Pénzköltés egy hét alatt:")
print(költesek)
print()

osszesen = sum(költesek)
atlag = osszesen / len(költesek)
print("1. Napi átlagos költés:", round(atlag, 0), "Ft")
print()

db_2000_felett = 0
for k in költesek:
    if k > 2000:
        db_2000_felett += 1

print("2. 2000 Ft felett:", db_2000_felett, "alkalommal")
print()

maximum = max(költesek)
index = költesek.index(maximum)
nap = napok[index]

print("3. Legtöbb költés:", nap, "napon -", maximum, "Ft")
print()

zsebpenz = int(input("4. Mennyi zsebpénzt adtak? "))
maradek = zsebpenz - osszesen

print()
if maradek > 0:
    print("Igen, maradt pénz:", maradek, "Ft")
else:
    print("Nem maradt pénz. Hiány:", abs(maradek), "Ft")
