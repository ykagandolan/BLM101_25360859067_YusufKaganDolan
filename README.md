# BLM101_25360859067_YusufKaganDolan
BLM101 Dönem Projesi / Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)
# BLM101 Bilgisayar Mühendisliğine Giriş - Dönem Projesi

## Öğrenci Bilgileri
* **Ad Soyad:** Yusuf Kağan Dolan
* **Öğrenci Numarası:** 25360859067
* **Bölüm:** Bilgisayar Mühendisliği

## Proje Konusu
**3. Grup:** Bilgisayar Mimarisi ve Bit Düzeyinde İşlemler — Sanal Donanım Durum Paneli (Bit Maskeleme Konsolu)

## Kurulum ve Çalıştırma
* **Gereksinimler:** Python 3.6 veya üzeri. Harici kütüphane gerektirmez.
* **Çalıştırma:** Proje dizininde terminali açarak aşağıdaki komutu çalıştırınız:
```bash
python src/donanim_durum_paneli.py
```

## Proje ve Algoritma Açıklaması
Program, 8 donanım özelliğinin açık/kapalı durumunu tek bir 8-bitlik sayıda tutar. Her bit bir özelliğe aittir (1: açık, 0: kapalı). Bir özelliğin maskesi `1 << bit_no` ile üretilir ve işlemler bu maske ile yapılır:
* **Açma:** `durum | maske` (OR)
* **Kapatma:** `durum & ~maske` (AND ve NOT)
* **Tersine çevirme:** `durum ^ maske` (XOR)

Fonksiyonlar: `menu_goster`, `maske_olustur`, `ozellik_acik_mi`, `durum_goster`, `bit_sec`, `ozellik_ac`, `ozellik_kapat`, `ozellik_cevir`, `main`.
