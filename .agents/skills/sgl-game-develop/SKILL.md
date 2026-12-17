---
name: sgl-game-develop
description: "İstenen oyun davranışını proje dosyalarında uygulamak, hata düzeltmek veya sınırlı refactor yapmak için kullan."
---

# Geliştirme

## Proje sınırı

Çalıştığın Unity kökünü Assets, Packages ve ProjectSettings ile doğrula. Geçerli AGENTS.md talimatlarını ve varsa Docs/SGL/PROJECT.md içindeki oyun kimliğini oku. Yalnızca bu kökte, görevle ilgili DECISIONS.md, NEXT.md ve LEARNING.md bölümlerini Docs/SGL altında kullan. Kök veya kimlik uyuşmazsa işlem yapmadan netleştir. Başka bir oyunun kayıtlarını, eski sohbet bilgisini veya dışarı yönlenen dosya bağlantılarını kullanma. Şablonlar gerçek proje kaydı sayılmaz.

## Görev

Açıkça istenen davranışı değiştiren en küçük tutarlı yamayı üret. Sadece plan istendiyse planla kal.

1. Mevcut değişiklikleri, Unity sürümünü, ilgili assembly ve çağıranları kontrol et. Başlangıç davranışını ve kabul koşulunu birer cümlede anlat.
2. Sahne yaşam döngüsü, kayıtlı prefab referansları ve veri sahipliğine göre tasarla. Alan yeniden adlandırılırken serileştirilmiş değerleri koru. Olay aboneliği ile çözülmesini ve tekrar başlatma sırasını birlikte düşün. Kullanıcının yerel değişikliklerini koru.
3. Proje kalıplarını izle. Sırf örnek için paket, DI çatısı veya yeni servis ekleme. Unity varlığını taşırken ilişkili .meta ve GUID bağlarını koru. Üretilmiş Library ve Temp dosyalarını düzenleme.
4. Uygun en dar testi seç. Saf mantık için EditMode, yaşam döngüsü için PlayMode veya hedef cihaz. İlk çalıştırma, tekrar başlatma ve bir hata durumunu kontrol et. Çalıştıramadıysan nedenini ve tekrar adımını yaz.

## Teslim

Değişen davranış, dosyalar, gerçek test sonucu, kalan risk ve gerekirse geri alma adımı. Karar veya iş listesini yalnızca istenirse güncelle. Yayın başlatma.
