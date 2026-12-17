---
name: sgl-game-release
description: "Unity, GitHub Actions veya Fastlane ile Android ve iOS derleme, imzalama ve mağazaya teslim akışını incelemek veya düzenlemek için kullan."
---

# CI/CD ve Mağaza

## Proje sınırı

Çalıştığın Unity kökünü Assets, Packages ve ProjectSettings ile doğrula. Geçerli AGENTS.md talimatlarını ve varsa Docs/SGL/PROJECT.md içindeki oyun kimliğini oku. Yalnızca bu kökte, görevle ilgili DECISIONS.md, NEXT.md ve LEARNING.md bölümlerini Docs/SGL altında kullan. Kök veya kimlik uyuşmazsa işlem yapmadan netleştir. Başka bir oyunun kayıtlarını, eski sohbet bilgisini veya dışarı yönlenen dosya bağlantılarını kullanma. Şablonlar gerçek proje kaydı sayılmaz.

## Görev

Hedef platform, uygulama kimliği, sürüm, kanal ve istenen işlem düzeyini belirle. Projedeki çağıran ve paylaşılan iş akışı, Fastfile, Unity sürümü ve ortam kurallarını incele. Başka oyunun teslim durumunu örnek alma.

- Android için test, imzalı AAB, sürüm kodu, hedef Play kanalı ve mağaza yanıtını ayrı değerlendir. APK oluşması veya iç test kabulü üretim yayını anlamına gelmez.
- iOS için macOS ve Xcode ortamı, imzalama, provisioning, archive veya IPA, App Store Connect yüklemesi, işleme, TestFlight ve mağaza incelemesini ayrı değerlendir.
- Gizli değerleri okuma, yazdırma veya dosyaya ekleme. Sadece gerekli değişken adlarını ve ortam sınırlarını ver. İstenen yamada mevcut çağıranları, hedef branch filtresini ve sınırlı yetkileri koru. Testin dışarıya yükleme tetikleyip tetiklemediğine bak.
- Belirsiz yüklemede yeniden denemeden önce aynı build numarası, mevcut çıktı, run ve mağaza durumunu eşleştir. İnceleme veya yerel değişiklik talebi uzaktaki işi tetikleme yetkisi vermez. Açıkça istenen hedef, sürüm ve kanal dışında yayın işlemi yapma.

## Teslim

Her platform için aşama, mevcut yapılandırma, çalıştırma kanıtı, mağaza kanıtı, engel ve takip adımı. Ulaşılamayan sonucu doğrulanmadı olarak bırak.
