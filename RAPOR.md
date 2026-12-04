# RadioTR Proje İnceleme Raporu

## 1. Genel Bakış

**Proje Adı:** RadioTR Player  
**Geliştirici:** Erkan Işık  
**Proje Türü:** Masaüstü internet radyo oynatıcı uygulaması  
**Dil:** Python 3  
**Lisans:** GNU General Public License v3.0 (GPL-3.0)  
**Depo:** github.com/erkanisik1/RadioTR  

RadioTR, kullanıcıların internet radyo istasyonlarını dinlemesini, yeni istasyon eklemesini, düzenlemesini ve silmesini sağlayan modern bir masaüstü uygulamasıdır. Aynı zamanda VU metre (ses seviyesi göstergesi) ile ses seviyesini görsel olarak takip etme özelliğine sahiptir.

---

## 2. Mimari ve Teknoloji Yığını

### 2.1 Kullanılan Teknolojiler

| Bileşen | Kullanım Amacı |
|---------|---------------|
| Python 3.8+ | Ana programlama dili |
| PyQt6 | Kullanıcı arayüzü (GUI) çerçevesi |
| python-vlc | Radyo yayını oynatımı (VLC medya motoru) |
| PyAudio | Ses cihazı erişimi ve VU metriği için ses örneklendirme |
| NumPy | Ses verilerinin sayısal işlenmesi |
| SQLite | İstasyon ve ayarların yerel veritabanı saklama |
| QSystemTrayIcon | Sistem tepsisi (tray) desteği |

### 2.2 Dosya Yapısı

```
RadioTR/
├── player-v3.py          # Ana uygulama penceresi ve oynatma mantığı
├── vumetre.py            # VU metre (ses seviye göstergesi) widget'ı
├── veritabani_olustur.py # SQLite veritabanı oluşturma ve varsayılan istasyonlar
├── style.qss             # Qt Style Sheet (arayüz stil dosyası)
├── requirements.txt      # Python bağımlılıkları
├── README.md             # Proje dokümantasyonu
├── LICENSE               # GPL-3.0 lisansı
├── radio.jpg             # Proje logosu
├── playlist.db           # İstasyon veritabanı (oluşturulur)
├── radyo_veritabani.db   # Yedek/alternatif veritabanı
├── icons/                # Arayüz ikonları
│   ├── radio-icon.png
│   ├── play-green.png
│   └── stop-green.png
└── __pycache__/          # Derlenmiş Python önbellek dosyaları
```

---

## 3. Modül Analizi

### 3.1 player-v3.py (Ana Uygulama)

Bu dosya projenin kalbidir. `RadyoPlayer` sınıfı üzerinden aşağıdaki işlevleri içerir:

- **VLC entegrasyonu:** `vlc.Instance` ve `media_player_new` ile internet radyo akışları oynatılır. `MediaPlayerEncounteredError` olayı üzerinden hata yönetimi yapılır.
- **Veritabanı işlemleri:** SQLite üzerinden istasyon ekleme, düzenleme, silme ve listeleme işlemleri gerçekleştirilir.
- **İstasyonDialog:** Kullanıcıdan istasyon adı, URL ve tür bilgisi almak için kullanılan iletişim kutusu.
- **Sistem tepsisi (Tray):** `QSystemTrayIcon` ile uygulama arka plana alınır ve tepsiden gösterilip gizlenebilir.
- **Ses cihazı seçimi:** `pyaudio` ile sistemdeki çıkış cihazları listelenir ve seçilen cihaz `playlist.db` içindeki `ayarlar` tablosunda saklanır.
- **Oynatma kontrolü:** Tek bir buton ile oynat/durdur işlemi; çift tıkla istasyon oynatma; sağ tıkla düzenle/sil menüsü.
- **Görselleştirme:** `QTimer` ile 75 ms aralıklarla VU metre güncellenir.

#### Önemli metodlar:
- `toggle_play_stop()` — Oynat/durdur geçişi
- `play_selected_station()` — Seçili istasyonu VLC ile oynatma
- `load_stations()` — Veritabanından istasyonları listeye yükleme
- `add_station_to_db()` / `update_station_in_db()` / `delete_station()` — CRUD işlemleri
- `select_audio_device()` — Ses çıkış cihazı seçimi ve kaydı
- `update_visualizer()` — VU metriği güncelleme

### 3.2 vumetre.py (VU Metre Widget'ı)

`VUMeterWidget` sınıfı, PyQt6 `QWidget`'den türetilmiş iki kanallı (sol/sağ) bir ses seviye göstergesidir.

- **PyAudio stream:** Sistem ses monitör cihazından (pactl ile PulseAudio monitor cihazı bulunur) gerçek zamanlı ses örneği alınır.
- **NumPy işleme:** Gelen ses verisi `np.int16` olarak okunur, sol ve sağ kanallar ayrıştırılır ve mutlak değer ortalaması üzerinden seviye hesaplanır.
- **Yumuşatma (Smoothing):** Seviye değeri önceki değerle %70 oranında karıştırılarak titreme azaltılır.
- **Görsel çizim:** 20 segmentlik çubuklar; yeşil (0–0.6), sarı (0.6–0.85), kırmızı (0.85–1.0) eşikleriyle renklendirme yapılır.
- **Geri dönüş (Fallback):** Ses cihazı bulunamazsa rastgele seviye değeri ile simülasyon moduna geçer.

### 3.3 veritabani_olustur.py (Veritabanı Yönetimi)

`playlist.db` adlı SQLite veritabanını oluşturur ve şu tabları içerir:

| Tablo | Sütunlar | Açıklama |
|-------|----------|----------|
| `istasyonlar` | `id`, `isim`, `url` (UNIQUE), `tur` | Radyo istasyon kayıtları |
| `ayarlar` | `anahtar` (PRIMARY KEY), `deger` | Uygulama ayarları (ör. output cihazı) |

Varsayılan olarak 11 Türk radyo istasyonu (Power FM, Radyo D, NTV Radyo, TRT FM, Slow Türk, Fenomen, Joy FM, Kral Pop, Metro FM, ALEM FM, Kafa Radyo) yüklenir.

### 3.4 style.qss (Arayüz Stili)

Karanlık tema (dark theme) destekleyen Qt Style Sheet. Arka plan `#3c3c3c`, metinler `#f0f0f0` renklerinde tasarlanmıştır. Butonlar, liste öğeleri ve scrollbar için özel stiller tanımlanmıştır.

---

## 4. Özellikler

| Özellik | Açıklama |
|---------|----------|
| İstasyon CRUD | Ekle, düzenle, sil, listele |
| Veritabanı saklama | SQLite (`playlist.db`) |
| VLC oynatma | İnternet radyo akışları |
| VU metre | İki kanallı ses seviye göstergesi |
| Modern arayüz | PyQt6 + QSS dark theme |
| Sistem tepsisi | Arka planda çalışma, tepsiden göster/gizle |
| Ses cihazı seçimi | Çıkış cihazı seçme ve kalıcı kaydetme |
| Tooltip | Liste öğelerinde kullanım rehberi |
| Hata yönetimi | Yayın hatasında kullanıcıya bildirim |

---

## 5. Kurulum ve Çalıştırma

### Gereksinimler
- Python 3.8+
- VLC media player (sisteminde kurulu olmalı)
- PortAudio (Linux için sistem paketi)

### Bağımlılıklar (`requirements.txt`)
```
PyQt6>=6.0.0
python-vlc>=3.0.0
PyAudio>=0.2.11
numpy>=1.20
```

### Kurulum komutları
```bash
# Sistem paketleri (Linux)
sudo apt install portaudio19-dev vlc

# Python paketleri
pip install -r requirements.txt

# Uygulamayı çalıştır
./player-v3.py
```

---

## 6. Değerlendirme

### Güçlü Yönler
1. **Modüler yapı:** Oynatma mantığı, VU metre ve veritabanı işlemleri ayrı dosyalarda organize edilmiş.
2. **Kullanıcı dostu arayüz:** Modern dark theme, sistemi tepsisi desteği ve basit kontroller.
3. **Gerçek zamanlı görselleştirme:** VU metriği ile ses seviyesi geri bildirimi.
4. **Kalıcı ayarlar:** Seçilen ses cihazı veritabanında saklanıyor, uygulama kapatıldığında kaybolmuyor.
5. **Kapsamlı hata yönetimi:** Veritabanı hataları, oynatma hataları ve geçersiz cihaz seçimi durumları ele alınmış.

### Geliştirilebilecek Alanlar
1. **VU metriği mantığı:** Şu anki uygulama, `audio_get_volume()` üzerinden sabit bir seviye alıp rastgele bir "zıplama" ekliyor; gerçek ses spektrumu analizini PyAudio stream üzerinden yapıyor ancak bu iki veri kaynağı tam olarak senkronize değil. Gerçek zamanlı FFT tabanlı analiz eklenebilir.
2. **Test kapsamı:** Birim testler (unit tests) mevcut değil.
3. **Paketleme:** Uygulama sadece Python script olarak dağıtılıyor; PyInstaller gibi bir araçla tek dosyalık yürütülebilir dosya hale getirilebilir.
4. **URL doğrulama:** İstasyon eklenirken URL'nin geçerli bir radyo akışı olup olmadığı kontrol edilebilir.
5. **Otomatik güncelleme:** İstasyon listesinin internetten güncellenmesi özelliği eklenebilir.
6. **Kayıt özelliği:** Yayın kaydı (record) özelliği eksik.

---

## 7. Sonuç

RadioTR, Türkçe olarak geliştirilmiş, açık kaynaklı ve işlevsel bir internet radyo oynatıcısıdır. PyQt6 arayüzü, VLC oynatma motoru, SQLite veritabanı ve PyAudio tabanlı VU metriği gibi modern bir teknoloji yığını kullanıyor. Proje çalışır haldedir ve küçük çaplı bir masaüstü medya uygulaması olarak ihtiyaçlarını karşılıyor. Yukarıda belirtilen geliştirme alanları ele alındığında daha güçlü ve üretime hazır bir hale gelebilir.

---

**Rapor Tarihi:** 05 Aralık 2026  
**Rapor Hazayan:** AI Asistan