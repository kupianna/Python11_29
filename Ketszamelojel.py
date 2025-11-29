"""KEttő szám előjele megegyezik-e?"""
#elsőre bekérem

szam1 = []
szam2 = []

if (szam1 > 0 and szam2 > 0
    or szam1 < 0 and szam2 < 0
    or szam1 == 0 and szam2 == 0):
    print("Mindkettő negatív")
else:
    print ("Nem egyezik")
