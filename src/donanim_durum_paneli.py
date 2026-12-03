"""
Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)

8 donanım özelliğinin açık/kapalı durumu tek bir 8-bitlik tamsayıda tutulur.
Her bit bir özelliğe karşılık gelir (bit numarası = özelliğin listedeki sırası).
Durum değişiklikleri bitwise OR, AND+NOT ve XOR işlemleriyle yapılır.
"""

# Listedeki sıra, özelliğin bit numarasıdır (0. eleman -> bit 0).
OZELLIKLER = [
    "Güç",            # bit 0
    "Wi-Fi",          # bit 1
    "Bluetooth",      # bit 2
    "Kamera",         # bit 3
    "Uçak Modu",      # bit 4
    "Mobil Veri",     # bit 5
    "Pil Tasarrufu",  # bit 6
    "Sessiz Mod",     # bit 7
]

AYIRICI = "-----------------------------"


def menu_goster():
    # Ana menüyü ekrana yazdırır.
    print(AYIRICI)
    print("1- Durumları Gör")
    print("2- Bir Özelliği Aç")
    print("3- Bir Özelliği Kapat")
    print("4- Bir Özelliği Tersine Çevir")
    print("5- Çıkış")
    print(AYIRICI)


def maske_olustur(bit_no):
    # 1'i bit_no kadar sola kaydırır; sadece o bitin 1 olduğu maskeyi üretir.
    return 1 << bit_no


def ozellik_acik_mi(durum, bit_no):
    # Maske ile AND yapar; sonuç 0'dan farklıysa o bit 1'dir.
    return (durum & maske_olustur(bit_no)) != 0


def durum_goster(durum):
    # Bit numaralarını, 8 bitlik kutucukları ve her özelliğin durumunu yazdırır.
    print(AYIRICI)
    # Soldan sağa 7'den 0'a doğru yazılır (ikilik gösterimin sırası).
    print("Bit no : " + " ".join(f"{n:^3}" for n in range(7, -1, -1)))
    print("Değer  : " + " ".join(f"[{b}]" for b in format(durum, "08b")))
    print(f"Sayısal değer: {durum}")
    print()
    for bit_no, ad in enumerate(OZELLIKLER):
        etiket = "AÇIK" if ozellik_acik_mi(durum, bit_no) else "kapalı"
        print(f"  {bit_no} - {ad:<14}: {etiket}")
    print(AYIRICI)


def bit_sec(islem_adi):
    # Özellikleri listeler, kullanıcıdan geçerli bir bit numarası alır ve döndürür.
    print(f"\n{islem_adi} için bir özellik seçin:")
    for bit_no, ad in enumerate(OZELLIKLER):
        print(f"  {bit_no} - {ad}")
    while True:
        girdi = input("Bit numarası: ").strip()
        if not girdi.isdecimal():
            print("Lütfen bir sayı giriniz.")
        elif int(girdi) >= len(OZELLIKLER):
            print(f"Lütfen 0 ile {len(OZELLIKLER) - 1} arasında bir sayı giriniz.")
        else:
            return int(girdi)


def ozellik_ac(durum, bit_no):
    # OR: maskedeki bit 1 olduğu için ilgili bit kesin 1 olur, diğerleri değişmez.
    return durum | maske_olustur(bit_no)


def ozellik_kapat(durum, bit_no):
    # ~maske ilgili biti 0, diğerlerini 1 yapar; AND ile sadece o bit sıfırlanır.
    return durum & ~maske_olustur(bit_no)


def ozellik_cevir(durum, bit_no):
    # XOR: maskedeki 1 ile eşleşen bit tersine döner, diğerleri değişmez.
    return durum ^ maske_olustur(bit_no)


def main():
    # Tüm özellikler başlangıçta kapalıdır: 00000000
    durum = 0
    print("=== Sanal Donanım Durum Paneli ===")

    while True:
        menu_goster()
        secim = input("Yapmak istediğiniz işlem: ").strip()

        if secim == "1":
            durum_goster(durum)
        elif secim == "2":
            durum = ozellik_ac(durum, bit_sec("Açmak"))
            durum_goster(durum)
        elif secim == "3":
            durum = ozellik_kapat(durum, bit_sec("Kapatmak"))
            durum_goster(durum)
        elif secim == "4":
            durum = ozellik_cevir(durum, bit_sec("Tersine çevirmek"))
            durum_goster(durum)
        elif secim == "5":
            print("Çıkış yapılıyor...")
            break
        else:
            print("Geçersiz seçim, lütfen 1-5 arasında bir sayı giriniz.")


if __name__ == "__main__":
    main()
