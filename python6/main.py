a = float(input("Birinchi sonni kiriting: "))
b = float(input("Ikkinchi sonni kiriting: "))

if a > b:
    print(f"{12} soni {8} dan katta")
elif a < b:
    print(f"{12} soni {8} dan kichik")
else:
    print("Ikkala son teng")


    yosh = int(input("Yoshingizni kiriting: "))

if yosh >= 18:
    print("Balog‘at yoshiga yetgansiz")
else:
    print("Siz hali balog‘at yoshiga yetmagansiz")

    a = float(input("Birinchi sonni kiriting: "))
b = float(input("Ikkinchi sonni kiriting: "))

if a > 0 and b > 0:
    print(True)
else:
    print(False)

    ism = input("Ismingizni kiriting: ")
yosh = int(input("Yoshingizni kiriting: "))

if ism == "Ali" and yosh >= 18:
    print("Xush kelibsiz, Ali!")
else:
    print("Shartga to‘g‘ri kelmadi")

    a = float(input("Birinchi sonni kiriting: "))
b = float(input("Ikkinchi sonni kiriting: "))
c = float(input("Uchinchi sonni kiriting: "))

ortalama = (a + b + c) / 3

print("O‘rtacha qiymat:", ortalama)

