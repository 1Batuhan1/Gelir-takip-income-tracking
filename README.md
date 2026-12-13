<div align="center">

# 💰 Gelir Takip

**Aylık maaş, gider ve ek gelirini tek pencerede takip et; ay sonunda ne kalacağını anında gör.**

`Kalan = Maaş + Ek gelir − Giderler`

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Arayüz-Tkinter-2C5BB4)
![SQLite](https://img.shields.io/badge/Veri-SQLite-003B57?logo=sqlite&logoColor=white)
![Testler](https://img.shields.io/badge/testler-142%20geçiyor-2EA44F?logo=pytest&logoColor=white)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20Linux-lightgrey)

<img src="docs/kayitlar.png" alt="Kayıtlar sekmesi: ayın gider ve ek gelir listesi, altta maaş, ek gelir, giderler ve kalan özeti" width="760">

</div>

---

## ✨ Özellikler

- **Maaş bir kez girilir, sonraki aylara kendiliğinden taşınır.** Zam aldığında "bu aydan itibaren" yeni tutarı girersin; geçmiş aylar eski maaşıyla kalır, eski hesaplar bozulmaz.
- **Gider ve ek gelir kayıtları:** kira, fatura, market, freelance gelir… Her kayıt tarih, kategori ve açıklamayla tutulur.
- **Özet sekmesi:** önceki aya göre kalan ve gider değişimi, harcama oranı çubuğu, en yüksek gider ve kategori dağılımları.
- **Türkçe biçimler:** `1.234,56 ₺` ve `GG.AA.YYYY`. Tutar girişinde `1.234,56`, `1234,56`, `1,234.56` ve `₺ 500` kabul edilir. Belirsiz girişler (ör. `1,234`) sessizce yuvarlanmaz, düzeltmen istenir.
- **Türkçe sıralama:** tablo başlığına tıklayınca sütuna göre sıralanır; `ı`, `İ`, `ş` gibi harfler doğru yere düşer.
- **Klavye kısayolları:** `Enter` düzenle, `Delete` sil, `Ctrl+←` / `Ctrl+→` önceki / sonraki ay.
- **Verilerin sende kalır:** her şey bilgisayarındaki tek bir SQLite dosyasında tutulur. İnternet bağlantısı ya da hesap gerekmez.
- **Ek paket gerektirmez:** yalnızca Python'ın standart kütüphanesini kullanır.

<div align="center">
<img src="docs/ozet.png" alt="Özet sekmesi: önceki aya göre karşılaştırma, harcama oranı, gider ve ek gelir dağılımı" width="760">
</div>

## 🚀 Hızlı başlangıç

Python 3.10 veya üstü yeterli; Tkinter Python ile birlikte gelir (Linux'ta gerekirse `sudo apt install python3-tk`).

```bash
git clone https://github.com/1Batuhan1/Gelir-takip-income-tracking.git
cd Gelir-takip-income-tracking

python -m gelir_takip --demo   # örnek verilerle dene, hiçbir şey kaydedilmez
python -m gelir_takip          # gerçek kullanım
```

| Komut | Ne yapar |
|---|---|
| `python -m gelir_takip` | Verileri `~/.gelir_takip/gelir.db` dosyasında tutar |
| `python -m gelir_takip --demo` | Örnek verilerle açılır, veriler yalnızca bellekte durur |
| `python -m gelir_takip --db yol/gelir.db` | Başka bir veritabanı dosyası kullanır |

## 📖 Kullanım

1. **Maaş Gir / Maaşı Düzenle** ile o aydan itibaren geçerli maaşı gir.
2. **＋ Gider Ekle** ve **＋ Ek Gelir Ekle** ile kayıtlarını ekle.
3. Ayın sonunda ne kalacağını alttaki özette, ayrıntıları **Özet** sekmesinde gör.

- **Maaş geçmişi:** maaş formunda hangi aydan itibaren hangi maaşın geçerli olduğu listelenir. Yanlış girilen kayıt kaldırılırsa o aydan sonrası için bir önceki maaş geçerli olur.
- **Tümünü Sil…:** baştan başlamak için tüm aylardaki gider, ek gelir ve maaş geçmişini siler. Önce kaç kaydın silineceğini gösterip onay ister (varsayılan düğme "Hayır"). **Geri alınamaz.**

## 📦 Windows için .exe

Python kurulu olmayan bir bilgisayarda çift tıklayarak açılan tek dosya oluşturmak için:

```bash
pip install pyinstaller
python -m PyInstaller --noconfirm --onefile --windowed --name GelirTakip baslat.py
```

Çıktı `dist\GelirTakip.exe` olur. Veriler yine `~/.gelir_takip/gelir.db` dosyasında tutulduğu için exe'yi taşımak ya da yeniden derlemek kayıtlarını etkilemez.

## 🏗️ Mimari

Arayüz ile iş mantığı baştan ayrı tutuldu. Arayüz yalnızca `ButceServisi` ve `formatting` ile konuşur; SQLite'ı ya da hesaplamayı bilmez. Böylece ileride PySide6 arayüzüne geçerken yalnızca `ui_*` klasörü yeniden yazılacak.

```
gelir_takip/
├── models.py       Gider / ek gelir kaydı, geçerlilik başlangıcı olan maaş, doğrulama
├── formatting.py   1.234,56 ₺ ve GG.AA.YYYY biçimleme / ayrıştırma
├── db.py           SQLite: gelir, gider, maas tabloları (tutarlar kuruş cinsinden tamsayı)
├── hesaplama.py    Aylık özet, bütçe (kalan, harcama oranı), ay karşılaştırma
├── servis.py       Arayüzlerin tek giriş noktası (ButceServisi)
├── demo.py         --demo için örnek veri
└── ui_tk/          Tkinter arayüzü (ana pencere, formlar, özet sekmesi, grafikler, tema)
tests/              pytest testleri
baslat.py           PyInstaller giriş noktası
```

## 🧪 Testler

```bash
pip install -r requirements.txt
python -m pytest
```

## 🗺️ Yol haritası

- [x] Veri modeli ve SQLite veri katmanı
- [x] İş mantığı ve testler
- [x] Tkinter arayüzü: ay seçici, kayıt tablosu, maaş ve kayıt formları
- [x] Özet sekmesi: önceki ayla karşılaştırma, harcama oranı, kategori dağılımı
- [x] Cilalama: Türkçe sıralama, hata pencereleri, para girişi, maaş geçmişi
- [x] Windows için tek dosya .exe (PyInstaller)
- [ ] PySide6 ile yeni, profesyonel görünümlü arayüz (`ui_qt/`)
- [ ] CSV dışa / içe aktarma
