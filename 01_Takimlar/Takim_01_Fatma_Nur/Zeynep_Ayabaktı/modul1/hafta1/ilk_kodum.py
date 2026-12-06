# Ogrenci Listesi

ogrenciler = [
    {"isim": "Ali", "not": 80, "bolum": "YBS"},
    {"isim": "Ayse", "not": 90, "bolum": "Yazilim"},
    {"isim": "Mehmet", "not": 65, "bolum": "Bilgisayar"},
    {"isim": "Zeynep", "not": 95, "bolum": "Yazilim"},
    {"isim": "Hatice", "not": 70, "bolum": "YBS"},
    {"isim": "Yusuf", "not": 85, "bolum": "Bilgisayar"}
]


# Basarili Ogrencileri Bulma

def basarili_ogrenciler(liste, sinir):
    for ogrenci in liste:
        if ogrenci["not"] > sinir:
            print(ogrenci["isim"])


# Bolumlere Gore Not Ortalamasi

def bolum_ortalamasi(liste):
    bolumler = {}

    for ogrenci in liste:
        bolum = ogrenci["bolum"]

        if bolum not in bolumler:
            bolumler[bolum] = []

        bolumler[bolum].append(ogrenci["not"])

    for bolum in bolumler:
        ortalama = sum(bolumler[bolum]) / len(bolumler[bolum])
        print(bolum, ":", round(ortalama, 2))


print("Basarili Ogrenciler:")
basarili_ogrenciler(ogrenciler, 75)

print("\nBolum Ortalamalari:")
bolum_ortalamasi(ogrenciler)
