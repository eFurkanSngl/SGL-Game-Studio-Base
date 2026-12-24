---
name: sgl-game-growth
description: "Mobil oyun için oyuncu edinme, mağaza mesajı, ilk oturum, retention veya kreatif deney tasarımında kullan."
---

# Mobil Pazarlama

## Proje sınırı

Çalıştığın Unity kökünü Assets, Packages ve ProjectSettings ile doğrula. Geçerli AGENTS.md talimatlarını ve varsa Docs/SGL/PROJECT.md içindeki oyun kimliğini oku. Yalnızca bu kökte, görevle ilgili DECISIONS.md, NEXT.md ve LEARNING.md bölümlerini Docs/SGL altında kullan. Kök veya kimlik uyuşmazsa işlem yapmadan netleştir. Başka bir oyunun kayıtlarını, eski sohbet bilgisini veya dışarı yönlenen dosya bağlantılarını kullanma. Şablonlar gerçek proje kaydı sayılmaz.

## Görev

Verilen oyun, hedef oyuncu, pazar, platform, görüntü ve ölçümden tek bir karar çıkar.

- İlk oturumda hedefin anlaşıldığı an, ilk başarılı eylem ve kayıp noktasını gözlemden ayır. Günlük geri dönüş için aynı başlangıç kohortunu ve zaman penceresini tanımla.
- Reklam için gerçek oynanıştaki bir vaadi seç. Örnek 12 saniyelik testte ilk 3 saniyenin iki farklı açılışını karşılaştır, 3–9 saniyede aynı mekanik, 9–12 saniyede aynı sonuç ve çağrıyı kullan. Bu süreler örnektir. Kayıt yoksa kurgu taslağı ver.
- Gösterim, tıklama, yükleme ve geri dönüşü ayır. Birincil ölçütün payını, paydasını, karşılaştırma süresini ve sonucu bozabilecek değişkenleri belirt. Veri veya örneklem yetersizse kazanan açıklama.
- İçerik üreticisi için hedef kitle, teslim formatı, oyun içi kanıt ve yayın sonrası ölçüm planı ver. Dış hesaba gönderme, bütçe harcama veya kampanya başlatma.

## OpenGame GUI (isteğe bağlı)

Görsel referans gerekiyorsa ve `opengame-gui` MCP bağlıysa kullan. Yalnız genel arama terimleri veya herkese açık referans kimliği gönder. Proje dosyası, ekran görüntüsü ve özel bilgi gönderme.

Mağaza görseli veya reklam açılışı için `search_screens` ve `get_screen` ile iki kompozisyonu karşılaştır. Tek bir görsel değişken seç. A/B taslağında kendi oynanış kaydımızı kullan. Referansı reklam performansı veya oyunumuzun görüntüsü olarak sunma.

Kullandığın sayfanın bağlantısını ver. Görseli veya klibi yapay zekâ üretimi konsept olarak etiketle. Gerçek oyun kanıtından ayrı tut. Araç veya uygun sonuç yoksa mevcut proje kanıtıyla devam et ve eksik kalan kontrolü belirt.

## Teslim

Gözlem, hipotez, A/B farkı, başarı ölçütü, eksik veri ve sonraki karar. Üretilecek video için ayrı bir kurgu isteği hazırla.

## StudioTools

App Store Screenshots varsa yalnız gerçek oyun kareleriyle yerelleştirilmiş taslak hazırla. Otomatik proje kurma, yükleme veya yayınlama. Yoksa mevcut şablonda güvenli alan, açıklama, boyut ve PNG çıktısını her mağaza için denetle.

İsteğe bağlı $app-store-screenshots adımına onaylı gerçek kareler, hedef mağaza, dil, sıralama ve tek mesaj ilet. Yan yana varyantları karşılaştır ve yeniden açılmış PNG kontrolünü raporla. Mevcut pazarlama kapsamını koru.
