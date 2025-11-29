
nap = 5
if nap >=1 and nap <= 5:
    print("hétköznap")
elif nap >=6 and nap <=7:
    print("hétvége")
else:
    print("hibás adat!")



nap = 6
if nap >=1 or nap <=5:
    print("hétköznap")
elif nap == 0 or nap== 6:
    print("hétvége")
else:
    print("hibás adat!")
