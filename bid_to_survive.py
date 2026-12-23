import random


class Esya:
    def __init__(self, ad, puan, korur):
        self.ad = ad
        self.puan = puan
        self.korur = korur


class Oyuncu:
    def __init__(self, ad):
        self.ad = ad
        self.bakiye = 10
        self.can = 3
        self.puan = 100
        self.envanter = []

    def satin_al(self, esya, fiyat):
        self.bakiye -= fiyat
        self.envanter.append(esya)

    def korunuyor_mu(self, tehlike):
        for e in self.envanter:
            if e.korur == tehlike:
                return True
        return False

    def elendi_mi(self):
        return self.can == 0 or self.puan <= 0

    def puan_hesapla(self):
        # geceler sonundaki puan + esyalar + kalan para
        toplam = self.puan + self.bakiye
        for e in self.envanter:
            toplam += e.puan
        return toplam


esyalar = [
    Esya("Çadır", 3, "yağmur"),
    Esya("Çakmak", 2, "soğuk"),
    Esya("Olta", 3, "açlık"),
    Esya("İlk yardım çantası", 4, "yaralanma"),
    Esya("Battaniye", 2, "soğuk"),
    Esya("Ütü", -1, "hiçbir şey"),   # tuzak esya, alan puan kaybeder
]

tehlikeler = ["yağmur", "soğuk", "açlık", "yaralanma"]


def acik_artirma(esya, oyuncular, sira):
    print(f"\nGelen eşya: {esya.ad}  (korur: {esya.korur}, puan: {esya.puan})")
    son_teklif = 0
    son_veren = None
    pas = 0

    while True:
        o = oyuncular[sira]
        print(f"{o.ad} (bakiye {o.bakiye} TL) | son teklif: {son_teklif}")
        cevap = input("Teklif ver ya da 'p' ile pas geç: ").strip().lower()

        if cevap == "p":
            if son_veren is not None:
                son_veren.satin_al(esya, son_teklif)
                print(f"{esya.ad} -> {son_veren.ad} aldı, {son_teklif} TL ödedi.")
                return
            pas += 1
            if pas == 2:
                print("Kimse almadı.")
                return
        elif not cevap.isdecimal():
            print("Sayı ya da 'p' yazmalısın!")
            continue
        else:
            teklif = int(cevap)
            if teklif <= son_teklif:
                print("Son tekliften yüksek olmalı!")
                continue
            if teklif > o.bakiye:
                print("O kadar paran yok!")
                continue
            son_teklif = teklif
            son_veren = o

        sira = 1 - sira   # sira diger oyuncuya gecer


# ---------- oyun basliyor ----------
oyuncular = [
    Oyuncu(input("1. oyuncunun adı: ")),
    Oyuncu(input("2. oyuncunun adı: ")),
]

# geceleri bastan belirleyip gosteriyoruz ki ona gore esya alsinlar
geceler = []
for i in range(4):
    geceler.append(random.choice(tehlikeler))

print("\n=== ADADA SENİ BEKLEYEN TEHLİKELER ===")
for i in range(4):
    print(f"{i + 1}. gece: {geceler[i]}")

print("\n=== AÇIK ARTIRMA BAŞLIYOR ===")
random.shuffle(esyalar)
for tur in range(len(esyalar)):
    # her esyada baslayan oyuncu degissin diye tur % 2
    acik_artirma(esyalar[tur], oyuncular, tur % 2)

print("\n=== ADADA 4 GECE ===")
for gece in range(4):
    olay = geceler[gece]
    input("\nGeceye geçmek için Enter'a bas...")
    print(f"{gece + 1}. gece: {olay}!")

    for o in oyuncular:
        if o.elendi_mi():
            continue   # elenmis oyuncu
        if o.korunuyor_mu(olay):
            o.puan += 10
            print(f"{o.ad} kurtuldu! (+10 puan)")
        else:
            o.can -= 1
            o.puan -= 20
            print(f"{o.ad} 1 can ve 20 puan kaybetti! Kalan can: {o.can}, puan: {o.puan}")

print("\n=== SONUÇ ===")

for o in oyuncular:
    print(f"{o.ad} - can: {o.can} | puan: {o.puan_hesapla()}")

o1 = oyuncular[0]
o2 = oyuncular[1]

if o1.elendi_mi() and o2.elendi_mi():
    print("İkiniz de elendiniz, berabere!")
elif o1.elendi_mi():
    print(o2.ad, "kazandı!")
elif o2.elendi_mi():
    print(o1.ad, "kazandı!")
elif o1.puan_hesapla() > o2.puan_hesapla():
    print(o1.ad, "kazandı!")
elif o2.puan_hesapla() > o1.puan_hesapla():
    print(o2.ad, "kazandı!")
else:
    print("Berabere!")
