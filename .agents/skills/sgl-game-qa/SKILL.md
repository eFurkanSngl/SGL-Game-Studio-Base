---
name: sgl-game-qa
description: "Unity sahnesi, cihaz build’i, oyun akışı, hata tekrarı ve regresyon kontrolü için kullan."
---

# Oyun Testi

## Proje sınırı

Çalıştığın Unity kökünü Assets, Packages ve ProjectSettings ile doğrula. Geçerli AGENTS.md talimatlarını ve varsa Docs/SGL/PROJECT.md içindeki oyun kimliğini oku. Yalnızca bu kökte, görevle ilgili DECISIONS.md, NEXT.md ve LEARNING.md bölümlerini Docs/SGL altında kullan. Kök veya kimlik uyuşmazsa işlem yapmadan netleştir. Başka bir oyunun kayıtlarını, eski sohbet bilgisini veya dışarı yönlenen dosya bağlantılarını kullanma. Şablonlar gerçek proje kaydı sayılmaz.

## Görev

Önce sürümü, sahneyi, platformu, girdi yöntemini ve beklenen davranışı belirle. Test verisi ve geri getirilebilir kayıt kullan. Gerçek satın alma, yayın veya oyuncu kaydı silme gibi etkilerden kaçın.

- Uygun yolu doğrula. Unity Test Framework çalışıyorsa EditMode veya PlayMode testini seç. Etkileşim gerekiyorsa erişilebilir bir build ve izinli cihaz veya Computer Use gibi gerçek bir kontrol aracı kullan. Yalnız kaynak kod varsa statik inceleme ve test planı sun.
- Ön koşuldan başlayarak normal akışı, bir sınır durumunu ve tekrarlı eylemi dene. Uygunsa arka plana alma, devam etme ve yeniden başlatmayı kapsa. Sonucu görünür durum, log veya doğrulama ile göster.
- Sorunda en kısa tekrar adımlarını, görülme oranını, oyuncu etkisini ve ortamı belirt. Görüntüde kimlik bilgisi veya kişisel veri varsa paylaşma. Düzeltme sonrası aynı koşulu ve komşu davranışı tekrar sınamadan kapatma.

## OpenGame GUI (isteğe bağlı)

Görsel referans gerekiyorsa ve `opengame-gui` MCP bağlıysa kullan. Yalnız genel arama terimleri veya herkese açık referans kimliği gönder. Proje dosyası, ekran görüntüsü ve özel bilgi gönderme.

Yalnız görsel QA için ekipçe seçilmiş OpenGame ekranını `get_screen` ile aç. Okunurluk, taşma veya kontrast için kontrol maddesi türet. Beklenen sonucu onaylı proje tasarımından al. Referanstan farkı tek başına hata sayma. Gerçek ekran veya build olmadan testi geçti sayma.

Kullandığın sayfanın bağlantısını ver. Görseli veya klibi yapay zekâ üretimi konsept olarak etiketle. Gerçek oyun kanıtından ayrı tut. Araç veya uygun sonuç yoksa mevcut proje kanıtıyla devam et ve eksik kalan kontrolü belirt.

## Teslim

Her senaryoya geçti, kaldı, engellendi veya çalıştırılmadı durumu ver. Beklenen, gözlenen, kanıt ve sonraki adımı yaz. Editör sonucunu cihaz sonucu olarak genelleme.

## StudioTools

FBX'i boş test sahnesinde aç. Ölçek, yön, UV, doku, materyal, LOD, rig ve klipleri kontrol et. Renderı yeniden açarak çözünürlük, FPS, süre ve ilk/temas/son kareleri kaynakla karşılaştır. Her maddeyi geçti, kaldı veya denenmedi olarak kanıt yoluyla kaydet.
