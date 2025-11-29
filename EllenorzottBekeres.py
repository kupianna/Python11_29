print ("3szám, ami >100 és páratlan")
paratlanok = []
joDb = 0
while joDb <3 :
    szam = int(input(f"{joDb+1}. szám: "))
    paratlan = szam % 2 == 1
    nagyobb100 = szam>100
    if paratlan and nagyobb100:
        paratlanok.append(szam)
        joDb += 1

    print("Biztosan van benne 3 páratlan, száznál nagyobb szám a listában.")
    i = 0
        while i < len(paratlanok):
              print(f"{i+1} páratlan: {paratlanok[i]}")
              i+= 1