# RadioTR Player

RadioTR Player, internet radyolarını dinleyebileceğiniz, istasyon ekleyip düzenleyebileceğiniz ve ses seviyesini görsel olarak takip edebileceğiniz modern bir masaüstü uygulamasıdır.

![RadioTR Logo](radio.jpg)

## Özellikler

- Radyo istasyonu ekleme, düzenleme ve silme
- SQLite veritabanında istasyon saklama
- VLC tabanlı radyo yayını oynatma
- **VU metre (ses seviyesi göstergesi)** - PyAudio gerekmez, VLC'den seviye alınır
- Modern ve sade PyQt6 arayüzü
- Favori istasyonlarınızı hızlıca seçme ve oynatma
- Oynat/Durdur için tek buton ve ikon desteği
- Kanal listesinde fareyle üzerine gelince bilgi gösteren tooltip
- **Sistem tepsisi (tray) menüsü** - Radyo listesi ile
- **Otomatik ses cihazı seçimi** - İlk başlatmada otomatik tespit

## Kurulum

### Gereksinimler

- Python 3.8+
- [VLC](https://www.videolan.org/vlc/) (sistemde kurulu olmalı)
- Gerekli Python paketleri:  
  - PyQt6  
  - python-vlc  
  - numpy  

**PyAudio gerekmez** - VU metre VLC'den seviye alır.

### Bağımlılıkların kurulumu

Önce sistem paketlerini yükleyin (Linux için):
```bash
sudo apt install portaudio19-dev vlc
```

Sonra Python paketlerini yükleyin:

```bash
pip install -r requirements.txt
```

### Uygulamayı Çalıştır

```bash
./player-v3.py
```

veya sistemine kurarak:
```bash
pip install .
radiotr
```

## Kullanım

```bash
./player-v3.py
```

- Yeni istasyon eklemek için "Yeni İstasyon Ekle" butonunu kullanın.
- Listeden bir istasyon seçip oynatmak için oynat/durdur butonunu kullanın.
- İstasyon üzerinde sağ tıklayarak düzenleyebilir veya silebilirsiniz.
- **Sistem tepsisine sağ tıklayarak radyo listesine erişin** - Çalan radyoya tıklayarak oynatabilirsiniz.
- VU metre ile ses seviyesini görsel olarak takip edebilirsiniz.

## Veritabanı

İstasyonlar `playlist.db` dosyasında saklanır. Veritabanı otomatik olarak oluşturulur.

## Otomatik Cihaz Seçimi

Uygulama ilk çalıştırmada sistemdeki ses çıkış cihazlarını tarayarak en uygununu otomatik olarak belirler ve `playlist.db` içinde kaydeder. Daha sonra değiştirmek isterseniz tray menüsünden "Ses Cihazı Seç" seçeneğini kullanın.

## Katkı ve Lisans

Bu proje GNU General Public License v3.0 lisansı ile yayınlanmıştır.  
Katkıda bulunmak için pull request gönderebilirsiniz.    
Görüş ve önerilerinizi <a href='https://github.com/erkanisik1/RadioTR/issues' target='_blank'><b>issues</b></a> açarak iletebilirsiniz.

---

**Geliştirici:** Erkan Işık  
GitHub: [github.com/erkanisik1](https://github.com/erkanisik1)