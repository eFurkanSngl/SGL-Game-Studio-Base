---
name: sgl-animation-studio
description: SGL Animation Studio oyun fragmanı, reklam, kısa film, Shorts, Blender animasyonu ve oyun videosu üretimi.
---

# SGL Animation Studio

1. Hedef süre, oran ve izleyici kararını belirle. Shorts için aksi belirtilmedikçe 1080×1920 ve 30 fps öner. Oyun reklamında gerçek oynanışı sinematik çekimlerden ayır.
2. ai-storyboard-director ve three-d-staging ile her plan için kare aralığı, eylem, lens, kamera hareketi ve geçiş yaz. three-d-mise-en-scene ile sürekliliği kontrol et.
3. procedural-blender-animation ile mevcut Blender kurulumunda çalış. Kaynağı koru. Oyun varlıklarını kopya sahnede kullan. three-d-modeling, three-d-rigging, three-d-body-animation ve three-d-hands-contacts içinden gerekenleri seç. Ağırlık, temas ve kaymayı ön izle.
4. three-d-lookdev ile ışık ve materyal testi yap. Düşük çözünürlükte animatik al. three-d-quality-review ile başlangıç, temas ve bitiş karelerini değerlendir.
5. three-d-finishing ve mevcut Remotion araçlarıyla kurgu, başlık ve dışa aktarımı tamamla. Süre, kare sayısı, renk, kırpma ve okunabilirliği doğrula. Sahne, ön izleme ve finali ayrı tut.

## İsteğe bağlı yerel araçlar

Aşağıdaki SGL bölümlerini kullan. Aynı isimli uzman zaten kurulu ve güvenilir ise yalnız gerekli adımda çağır. Dış komutları, indirmeleri veya ağ işlemlerini otomatik başlatma. AI Film için mevcut director-agent, ai-storyboard-director, character-asset, scene-asset ve prop-asset arasından gerekeni seç. Mevcut comfyui ve wangp bağlantılarını ancak yetkili bir iş için kullan. Başka oturumun iş akışını, modellerini veya kuyruğunu değiştirme. Girdi yoksa eksikliği bildir.

### procedural-blender-animation

Plan, FPS, birim ve çekim sınırlarını sabitle. Kopya sahnede kaba hareketi kur. Tam render öncesi düşük çözünürlüklü animatik ile kadraj ve zamanı doğrula.

### three-d-modeling

Ön/yan referansla silueti eşleştir. Pivot, normal, UV ve yüz sayısını ölç. Hareketli parçaları ayır ve hedef kamera ölçeğinde karşılaştır.

### three-d-rigging

Kemik hiyerarşisi ile deformasyon kontrollerini ayır. Dinlenme, aşırı dönüş ve temas pozlarında ağırlık taşmasını kontrol et.

### three-d-body-animation

Ana pozları ve ağırlık aktarımını belirle. Ayak kilidi, hız eğrisi ve takip hareketini kare kare kontrol et.

### three-d-hands-contacts

Nesneye yaklaşma, tutuş ve bırakma karelerini işaretle. Parmak kesişimi, boşluk ve temas kaymasını yakın planda test et.

### three-d-staging

Her planda tek eylem belirle. Lens, bakış yönü ve giriş-çıkış noktalarını çiz. Sessiz animatikte mesajı test et.

### three-d-mise-en-scene

Planlar arası eksen, ekran yönü ve hız sürekliliğini kur. Kesimden önce ve sonra öznenin konumunu karşılaştır.

### three-d-lookdev

Ana ve dolgu ışığını ayrı dene. Parlak bölgeler, kontrast ve materyal ayrımını hedef ekranda kontrol et.

### three-d-quality-review

Başlangıç, temas, kesim ve son kareleri karşılaştır. Sorun için kare numarası, kanıt, düzeltme ve yeniden test sonucu ver.

### three-d-finishing

Başlık ve altyazı güvenli alanını doğrula. Mevcut FFmpeg varsa çıktıyı yeniden aç ve süre, FPS, çözünürlük ve senkronu raporla.

## Ortak üretim paketi

Önce erişimi doğrula. Her işte yalnız ilgili uzmanı seç. Erişim yoksa yukarıdaki yerel kılavuzları kullan. Kayıtları başarı kanıtı sayma. Model veya eklenti kurma, token isteme ve harici iş başlatma.

- Senaryo, storyboard, karakter ve yönetim için ai-short-drama-production, ai-storyboard-director, character-asset, director-agent, female-image-aesthetics, produce-ai-video, prop-asset, scene-asset. Önce kısa plan ve devamlılık tablosu oluştur.
- Görsel stile göre birini seç — cyberpunk-design, epic-design, fantasy-design, horror-design, noir-design, romance-design, war-design, wuxia-design.
- Yerel 3D çekim için Blender MCP sahne bilgisini oku. Yukarıdaki başlıklarla aynı adlı 10 Blender uzmanından gerekeni kullan. Dış betikleri inceleme ve izin olmadan çalıştırma.
- Yerel video için comfyui becerisi ve comfyui veya wangp MCP. Yalnız hazır ve boş kaynakları kullan. Wan2.2 ve SeedVR2 mevcutsa kullanıcıya ait ayrı çıktı klasöründe çalış. Harici sağlayıcılar krea, minimax-h3 ve seedance varsayılan olarak kapalı.
- Yalnız özel düğüm geliştirme için comfyui-node-advanced, comfyui-node-basics, comfyui-node-datatypes, comfyui-node-frontend, comfyui-node-inputs, comfyui-node-lifecycle, comfyui-node-migration, comfyui-node-outputs, comfyui-node-packaging.
- Kurgu için mevcut Remotion ve FFmpeg. Oyun reklamında sgl-game-video briefine dön. Gerçek dosya, sürüm ve ölçülen sonuçları sgl-game-qa için aktar. Tripo işlemleri kullanıcıya aittir.
