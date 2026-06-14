# melek-voice (Meleğin Ses Telleri)

Melek Yapay Zeka Asistanı için özel olarak geliştirilmiş, yüksek kaliteli Türkçe ses sentezleme (Text-to-Speech / TTS) ve oynatma kütüphanesidir. Gelişmiş **Flow Matching** ses sentezleme altyapısını ve stüdyo kalitesindeki ses üretimini tek bir çatı altında birleştirir.

## Özellikler

*   **Çevrimdışı Çalışma (Offline):** Modeller ve stil tanımları kütüphane içine gömülüdür (~371 MB). İnternet bağlantısı olmadan stüdyo kalitesinde ses üretebilir.
*   **Stüdyo Kalitesi (44.1 kHz):** `44100 Hz` örnekleme frekansı ve `228` Mel-filtre bankası detayıyla doğal ve pürüzsüz ses sentezler.
*   **Speech Queue (Ses Kuyruğu):** Ardışık konuşma istekleri otomatik olarak sıraya alınır; sesler birbirinin üstüne binmez ve çakışma yaşanmaz.
*   **Senkron & Asenkron Çalma:** `block` parametresiyle ses çalarken kod akışını bekletebilir (senkron) veya arka planda çalışmasını sağlayabilirsiniz (asenkron).
*   **Ön Tanımlı Ses Tarzları (Presets):** Melek'in ses tonu için 5 farklı kadınsı ses tarzı yerleşik olarak sunulur.

---

## Kurulum

### GitHub Packages Üzerinden Kurulum
Paketi kendi GitHub deponuzdan doğrudan projenize dahil etmek için:
```bash
pip install --extra-index-url https://x-oauth-basic:GITHUB_TOKEN@pip.pkg.github.com/TearsFearsxf melek-voice
```
*(Buradaki `GITHUB_TOKEN` ifadesini, `read:packages` yetkisine sahip kişisel erişim tokenınız ile değiştirin.)*

### Yerel Kurulum (Geliştirici Modu)
Eğer kaynak kodunu indirip yerel olarak kurmak isterseniz `melek-voice` klasörü içerisindeyken:
```bash
pip install .
# veya kodların anlık güncellenmesi için:
pip install -e .
```

---

## Kullanım Kılavuzu

### 1. Başlangıç (En Temel Kullanım)
Kütüphaneyi dahil ettiğinizde model dosyaları paket içinden otomatik olarak çözümlenir:

```python
from melek_voice import MelekVoice

# Kütüphane gömülü model ve varsayılan 'dengeli' sesle başlar
voice = MelekVoice()

# Arka planda konuşur (Asenkron - program akışını dondurmaz)
voice.speak("Merhaba Efendim. Sistem başarıyla başlatıldı.")
```

### 2. Senkron Konuşma (`block=True`)
Özellikle kullanıcıya önemli bir bilgi verirken veya sistem kapanırken ses bitene kadar beklemek isteyebilirsiniz:

```python
# 'block=True' yapıldığında ses tamamen bitmeden bir sonraki satıra geçilmez
voice.speak("Görüşürüz Efendim, sistem kapatılıyor.", block=True)
print("Bu satır ancak ses bittikten sonra ekrana yazılır.")
```

### 3. Ses Tarzı Presetleri ve Değiştirme
Melek için optimize edilmiş 5 farklı ses tarzı hazırdır:

*   `"yumusak"` (Yumuşak ve pürüzsüz telaffuz)
*   `"sicak"` (Daha samimi ve derin tonlama)
*   `"derin"` (Maksimum pürüzsüzlük ve karizmatik tonlama)
*   `"zarif"` (Yavaş ve en ağır/feminen akış)
*   `"dengeli"` (Varsayılan - en dengeli ve kaliteli akış)

**Tanımlama esnasında stil seçmek:**
```python
voice = MelekVoice(voice_style="zarif")
```

**Çalışma zamanında stil değiştirmek:**
```python
# Sistem konuşurken anlık ses tarzını değiştirebilirsiniz
voice.set_style("yumusak")
voice.speak("Ses tonumu yumuşattım efendim.")
```

---

## Kütüphane İçeriği ve Dosya Yapısı

```
melek_voice/
├── __init__.py         # Dışa aktarılan sınıfları yönetir
├── engine.py           # Model yükleme, sentezleme, kuyruk yönetimi ve oynatma kodları
└── assets/             # Gömülü modeller ve ses tarzları
    ├── config.json     # Model konfigürasyonu (Supertonic 3)
    ├── onnx/           # Ses üreten ONNX modelleri
    └── voice_styles/   # F1..F5 ve M1..M5 ses tarzı vektörleri
```

## Geliştirici ve Lisans
*   **Geliştirici:** Melek AI Development
*   **Lisans:** Özel / Kurumsal (TearsFearsxf)
