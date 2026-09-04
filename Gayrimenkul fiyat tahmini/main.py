class BartinEmlakDegerleme:
    def __init__(self):
        self.il_puani = 65
        self.ilce_puanlari = {
            "merkez": 100, "amasra": 95, "inkumu": 90, "ulus": 70, "kurucaşile": 65
        }
        self.oda_puanlari = {"1+0": 50, "1+1": 60, "2+1": 75, "3+1": 90, "4+1": 100, "5+1+": 100}
        self.kat_puanlari = {"bodrum": 30, "giriş": 50, "ara kat": 100, "en üst": 75}
        self.isinma_puanlari = {"yerden": 100, "kombi": 95, "merkezi": 85, "soba": 30}
        self.balkon_puanlari = {"var": 100, "yok": 0}
        self.otopark_puanlari = {"kapalı": 100, "açık": 75, "yok": 0}

    def metrekare_puani(self, m2):
        if m2 < 60: return 40
        elif 60 <= m2 <= 90: return 60
        elif 91 <= m2 <= 120: return 80
        elif 121 <= m2 <= 150: return 95
        else: return 100

    def yas_puani(self, yas):
        if yas <= 5: return 100
        elif 6 <= yas <= 10: return 85
        elif 11 <= yas <= 20: return 65
        elif 21 <= yas <= 30: return 40
        else: return 20

    def ulasim_puani(self, mesafe_metre):
        if mesafe_metre <= 250: return 100
        elif 251 <= mesafe_metre <= 750: return 85
        elif 751 <= mesafe_metre <= 2000: return 60
        elif 2001 <= mesafe_metre <= 5000: return 40
        else: return 20

    def fiyat_hesapla(self, ev_bilgileri):
        puanlar = []
        puanlar.append(self.il_puani)
        puanlar.append(self.ilce_puanlari.get(ev_bilgileri["ilce"].lower(), 60))
        puanlar.append(self.metrekare_puani(ev_bilgileri["m2"]))
        puanlar.append(self.yas_puani(ev_bilgileri["yas"]))
        puanlar.append(self.ulasim_puani(ev_bilgileri["ulasim_mesafesi"]))
        puanlar.append(self.oda_puanlari.get(ev_bilgileri["oda"].lower(), 50))
        puanlar.append(self.kat_puanlari.get(ev_bilgileri["kat"].lower(), 50))
        puanlar.append(self.isinma_puanlari.get(ev_bilgileri["isinma"].lower(), 50))
        puanlar.append(self.balkon_puanlari.get(ev_bilgileri["balkon"].lower(), 0))
        puanlar.append(self.otopark_puanlari.get(ev_bilgileri["otopark"].lower(), 0))
        
        ortalama_puan = sum(puanlar) / len(puanlar)
        
        if ortalama_puan >= 85:
            fiyat = "4.000.000 TL - 5.500.000+ TL (Premium/Lüks Kategori)"
        elif ortalama_puan >= 70:
            fiyat = "2.800.000 TL - 4.000.000 TL (Yüksek Standart)"
        elif ortalama_puan >= 50:
            fiyat = "1.800.000 TL - 2.800.000 TL (Ortalama/Standart)"
        else:
            fiyat = "1.000.000 TL - 1.800.000 TL (Yenilenmesi Gereken/Uzak Konum)"
            
        return round(ortalama_puan, 2), fiyat


# === KULLANICI GİRİŞ (INPUT) ALANI ===
def veri_al_ve_hesapla():
    sistem = BartinEmlakDegerleme()
    
    print("-" * 50)
    print("🏡 BARTIN GAYRİMENKUL DEĞERLEME SİSTEMİ 🏡")
    print("-" * 50)
    
    while True:
        try:
            # Metinsel veriler (string)
            ilce = input("\nİlçe (Merkez/Amasra/İnkumu/Ulus/Kurucaşile): ").strip()
            
            # Sayısal veriler (integer)
            m2 = int(input("Evin Metrekaresi (Örn: 100): "))
            yas = int(input("Bina Yaşı (Örn: 3): "))
            
            oda = input("Oda Sayısı (1+0/1+1/2+1/3+1/4+1/5+1+): ").strip()
            kat = input("Bulunduğu Kat (Bodrum/Giriş/Ara Kat/En Üst): ").strip()
            isinma = input("Isınma Sistemi (Yerden/Kombi/Merkezi/Soba): ").strip()
            
            ulasim = int(input("En Yakın Toplu Taşımaya Uzaklık (Metre cinsinden, Örn: 400): "))
            
            balkon = input("Balkon var mı? (Var/Yok): ").strip()
            otopark = input("Otopark Durumu (Kapalı/Açık/Yok): ").strip()
            
            # Girilen verileri sözlük yapısına çevirme
            kullanici_evi = {
                "il": "Bartın",
                "ilce": ilce,
                "m2": m2,
                "yas": yas,
                "oda": oda,
                "kat": kat,
                "isinma": isinma,
                "ulasim_mesafesi": ulasim,
                "balkon": balkon,
                "otopark": otopark
            }
            
            # Hesaplama işlemini çağırma
            puan, tahmini_fiyat = sistem.fiyat_hesapla(kullanici_evi)
            
            # Sonucu yazdırma
            print("\n" + "=" * 50)
            print("📊 DEĞERLEME SONUCU")
            print("=" * 50)
            print(f"Ev Özeti: Bartın {ilce.capitalize()}, {m2}m2, {oda}")
            print(f"Sistem Puanı: {puan} / 100")
            print(f"Tahmini Piyasa Değeri: {tahmini_fiyat}")
            print("=" * 50)
            
        except ValueError:
            print("\n❌ HATA: Lütfen metrekare, yaş ve uzaklık gibi alanlara sadece sayı giriniz!")
        
        # Yeni işlem döngüsü
        devam = input("\nYeni ev hesaplamak ister misiniz? (Evet/Hayır): ").strip().lower()
        if devam == "hayır" or devam == "hayir":
            print("\nÇıkış yapılıyor. İyi günler dileriz!")
            break

# Programı başlat
if __name__ == "__main__":
    veri_al_ve_hesapla()