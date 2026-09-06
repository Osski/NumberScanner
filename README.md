# NumberScanner (iOS - Swift / SwiftUI)

**NumberScanner**, iPhone kamerasıyla tek bir hat üzerindeki sayı dizilerini (örneğin `475679754187`) gerçek zamanlı olarak okuyan (**Apple Vision OCR**) ve anında **yüksek çözünürlüklü barkod görseli** üreten modern bir iOS uygulamasıdır.

App Store inceleme ve gizlilik kurallarına tam uyumlu, yalın ve yalnızca sayıdan barkoda dönüştürme işlevine odaklanmış bir mimariye sahiptir.

---

## 🚀 Temel Özellikler

1. **Gerçek Zamanlı Tek Satır OCR (Vision Framework):**
   - Kamera vizöründeki yatay odak alanına (ROI - Region of Interest) odaklanır.
   - Çevredeki karmaşık yazıları filtreleyip yalnızca hedef sayı dizilerini okur.
   - Hatalı okumaları engellemek için ardışık kararlılık ve filtreleme uygular.

2. **Yüksek Çözünürlüklü Barkod Üreticisi (Code 128 / EAN-13):**
   - Sayı dizisini birebir net ve okunaklı barkoda dönüştürür.
   - CoreGraphics tabanlı vektörel kalitede, alt metinli keskin `UIImage` üretimi.

3. **Gelişmiş Kamera ve Tarayıcı Kontrolleri:**
   - Animasyonlu kırmızı lazer ve köşe vizör kılavuzları (`ScannerOverlayView`).
   - Fener (Torch) açma/kapama desteği.
   - Çift kademeli hızlı zoom (`1x` / `2x`) ve serbest `Pinch-to-zoom` desteği.
   - Algılama anında dokunsal titreşim (Haptic Feedback) bildirimi.

4. **Aksiyonlar ve Dışa Aktarım:**
   - 📤 **Paylaş:** AirDrop, Mesajlar, Dosyalar veya Mail ile görseli doğrudan paylaşma (`ShareLink`).
   - 📋 **Panoya Kopyala:** Barkod numarasını tek dokunuşla panoya kopyalama.
   - ⌨️ **Manuel Giriş & Canlı Önizleme:** Kameraya alternatif olarak elle sayı yazma veya panodan yapıştırma.
   - 🕒 **Tarama Geçmişi:** Yapılan tüm taramaları cihaz yerelinde (UserDefaults) saklama, arama ve tekrar açma.

---

## 📁 Proje Dosya Yapısı

```text
NumberScanner/
├── App/
│   └── NumberScannerApp.swift            # SwiftUI Uygulama Giriş Noktası
├── Services/
│   ├── EAN13BarcodeGenerator.swift       # Barkod Kodlama & Yüksek Çözünürlüklü Görsel Üretici
│   └── TextRecognitionService.swift      # Vision OCR & Sayı Filtreleme Servisi
├── ViewModels/
│   └── ScannerViewModel.swift            # Kamera akışı ve durum yönetimi
├── Views/
│   ├── ContentView.swift                 # Ana Ekran & Katman Koordinasyonu
│   ├── CameraScannerView.swift           # AVFoundation Kamera Önizleme Katmanı
│   ├── ScannerOverlayView.swift          # Lazer ve Kılavuz Vizör Çerçevesi
│   ├── BarcodeResultView.swift           # Barkod Görseli, Önizleme ve Paylaşım Butonları
│   ├── ManualInputView.swift             # Manuel Sayı Girişi & Canlı Barkod Önizleme
│   └── ScanHistoryView.swift             # Tarama Geçmişi ve Arama Sayfası
├── Models/
│   └── ScanRecord.swift                  # Barkod geçmiş kaydı veri modeli
└── Resources/
    └── Info.plist                        # Kamera Erişim İzni (NSCameraUsageDescription)
```

---

## 🛠️ App Store Hazırlığı

- **Sıfır Ağ Bağımlılığı / Arka Plan İsteği Yok:** Uygulama tamamen çevrimdışı (offline) çalışır.
- **Minimum İzinler:** Yalnızca kamera izni (`NSCameraUsageDescription`) gerektirir. Galeri erişimi, arka plan fetch veya processing izinleri tamamen kaldırılmıştır.
- **Gizlilik:** Kullanıcı verileri dışarı aktarılmaz, üçüncü taraf sunuculara veya arka plan servislerine gönderilmez.
