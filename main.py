class Fuqaro:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

    def fuqaro_info(self):
        return f"Ism: {self.name}, Yosh: {self.age}, Manzil: {self.address}"


class Xonadon:
    def __init__(self, address):
        self.address = address
        self.fuqarolar = []

    def fuqaro_qosh(self, fuqaro):
        self.fuqarolar.append(fuqaro)

    def xonadon_info(self):
        return f"Manzil: {self.address}, Aholi soni: {len(self.fuqarolar)}"


def yosh_filter(fuqarolar, min_age, max_age):
    natija = []
    for f in fuqarolar:
        if min_age <= f.age <= max_age:
            natija.append(f)
    return natija


def manzil_filter(fuqarolar, kalit):
    natija = []
    for f in fuqarolar:
        if kalit.lower() in f.address.lower():
            natija.append(f)
    return natija


def faylga_yoz(fayl_nomi, royxat):
    with open(fayl_nomi, "w", encoding="utf-8") as f:
        for odam in royxat:
            f.write(odam.fuqaro_info() + "\n")


if __name__ == "__main__":
    f1 = Fuqaro("Temur", 26, "Navoiy ko'chasi, 10-uy")
    f2 = Fuqaro("Nurxat", 16, "Navoiy ko'chasi, 10-uy")
    f3 = Fuqaro("Dilbaroy", 20, "Bog' ko'chasi, 5-uy")
    f4 = Fuqaro("Ali", 35, "Navoiy ko'chasi, 12-uy")

    xonadon1 = Xonadon("Navoiy ko'chasi, 10-uy")
    xonadon1.fuqaro_qosh(f1)
    xonadon1.fuqaro_qosh(f2)

    xonadon2 = Xonadon("Bog' ko'chasi, 5-uy")
    xonadon2.fuqaro_qosh(f3)

    xonadon3 = Xonadon("Navoiy ko'chasi, 12-uy")
    xonadon3.fuqaro_qosh(f4)

    print(xonadon1.xonadon_info())
    print(xonadon2.xonadon_info())
    print(xonadon3.xonadon_info())

    barcha_fuqarolar = [f1, f2, f3, f4]

    yoshlar = yosh_filter(barcha_fuqarolar, 18, 30)
    manzildagilar = manzil_filter(barcha_fuqarolar, "Navoiy")

    faylga_yoz("yosh_filter.txt", yoshlar)
    faylga_yoz("manzil_filter.txt", manzildagilar)

    print("\n--- Yosh bo'yicha (18-30) ---")
    for odam in yoshlar:
        print(odam.fuqaro_info())

    print("\n--- Manzil bo'yicha (Navoiy) ---")
    for odam in manzildagilar:
        print(odam.fuqaro_info())

    print("\nNatijalar 'yosh_filter.txt' va 'manzil_filter.txt' fayllariga yozildi.")
