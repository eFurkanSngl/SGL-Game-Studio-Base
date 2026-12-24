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

## Yardımcı kaynaklar
- [Blender paketleri](https://github.com/remi-kailli/blender-procedural-animation-skill) — ana üretim.
- [GameRig](https://github.com/Arminando/GameRig) — oyun rigleri. [Camera Shakify](https://github.com/EatTheFuture/camera_shakify) — takip kamerası. Eklenti etkinliğini kontrol et.
- [TripoSG](https://github.com/VAST-AI-Research/TripoSG) ve [SF3D](https://github.com/Stability-AI/stable-fast-3d) — isteğe bağlı yerel modeller. Ağırlık ve GPU gereksinimlerini kontrol et.
- [HUD](https://hudsandguis.com), [Rive](https://rive.app), [Lottie](https://lottiefiles.com) — ekran içi grafikler. Tam liste için sgl-games-art.
- Tripo Studio MCP sonraki aşamada. Oturum açma, yükleme veya kredi tüketimi yapma.
