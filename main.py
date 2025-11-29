#bekérjük adatbázisból kiolvassuk, stb.

joFhn = "admin"
joJsz = "123"

beFhn = "admin"
beJsz="123"
if beJsz==joJsz and beFhn==joFhn:
    print("Beléphet!")
else:
    print("NEM léphet be!")

vankeszpenz = True
vankartya = True
#nem javasolt:
#if vankeszpenz==True or vankartya==True:
if vankeszpenz or vankartya:
    print("tudok fizetni")
else:
    print("Nem tudok fizetni")
