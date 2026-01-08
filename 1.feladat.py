Ljegyek = [2, 2, 4, 5, 5, 3]

osszeg = sum(Ljegyek)
darab = len(Ljegyek)
atlag = osszeg / darab

print("Jegyek:", Ljegyek)
print("Átlag:", round(atlag, 2))

tizedes = atlag - int(atlag)

if tizedes == 0.5:
    print("\nAz átlag x.5, javítási lehetőség van!")
    
    valasz = input("Szeretnél javítani? (igen/nem): ")
    
    if valasz == "igen":
        uj_jegy = int(input("Melyik jegyre javítottál? "))
        
        Ljegyek.sort()
        Ljegyek[0] = uj_jegy
        
        uj_atlag = sum(Ljegyek) / len(Ljegyek)
        print("Új jegyek:", Ljegyek)
        print("Új átlag:", round(uj_atlag, 2))
        vegso_atlag = uj_atlag
    else:

        rossz_jegy = int(input("Melyik jegyre zárult a vizsga? "))
        
        Ljegyek.sort()
        Ljegyek[0] = rossz_jegy
        
        uj_atlag = sum(Ljegyek) / len(Ljegyek)
        print("Új jegyek:", Ljegyek)
        print("Új átlag:", round(uj_atlag, 2))
        vegso_atlag = uj_atlag
else:
    print("\nAz átlag nem x.5, nincs javítási lehetőség.")
    vegso_atlag = atlag

vegso_jegy = round(vegso_atlag)
print("\nHányasra zártuk félévkor:", vegso_jegy)
