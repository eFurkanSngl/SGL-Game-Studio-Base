---
name: sgl-game-3d
description: "Blender ile oyun nesnesi modelleme, optimizasyon, pivot, UV, materyal veya Unity için dışa aktarım istendiğinde kullan."
---

# Blender ve 3D

## Proje sınırı

Çalıştığın Unity kökünü Assets, Packages ve ProjectSettings ile doğrula. Geçerli AGENTS.md talimatlarını ve varsa Docs/SGL/PROJECT.md içindeki oyun kimliğini oku. Yalnızca bu kökte, görevle ilgili DECISIONS.md, NEXT.md ve LEARNING.md bölümlerini Docs/SGL altında kullan. Kök veya kimlik uyuşmazsa işlem yapmadan netleştir. Başka bir oyunun kayıtlarını, eski sohbet bilgisini veya dışarı yönlenen dosya bağlantılarını kullanma. Şablonlar gerçek proje kaydı sayılmaz.

## Görev

Mevcut teknik bütçeyi, kamera açısını, dünya ölçeğini, etkileşimi ve hedef platformu belirle. Görüntü incelemesi mesh üretildiğini kanıtlamaz.

1. Gerçek üretim için erişilebilir Blender arayüzü, çalışan Blender komutu veya doğrulanmış kontrol bağlantısı gerekir. Mevcut sahneyi kaydetmeden silme veya sıfırlama. Kullanıcının varlıklarının üzerine yazma.
2. Önce oyun kamerasında silüeti ve komşu nesnelerle oranı kur. Yakın planda okunacak kenarlar için kontrollü bevel ve tutarlı normaller kullan. Gizli yüzeyleri, UV taşmasını, malzeme sayısını ve doku bütçesini kontrol et.
3. Dönüş merkezi ve yere temas noktasına göre pivotu ayarla. Eksen, birim, uygulanmış dönüşüm, gerekiyorsa çarpışma geometrisi ve LOD seçimini netleştir.
4. Projedeki içe aktarıcının desteklediği biçimi kullan. Sadece istenen nesneleri dışa aktar. Temiz sahneye yeniden alarak ölçek, yön ve malzemeyi kontrol et. Unity’de görüntülenmediyse bunu ayrıca belirt.

## Teslim

Kaynak ve çıktı yolları, gerçek üçgen sayısı, ölçü, pivot, materyaller ve kontrol durumu. Blender erişimi yoksa modelleme tarifi veya talep edilen betiği ver. Betiğin çalışmadığını ve model üretilmediğini açıkla.

## StudioTools

Animasyon yönlendiricisinin procedural-blender-animation, three-d-modeling, three-d-rigging bölümlerini gerektiğinde kullan. Mobil mesh için üçgen, UV adası ve payı, texture çözünürlüğü ve bellek, LOD geçişi ve materyal sayısını proje bütçesiyle karşılaştır. FBX'i temiz Unity sahnesinde yeniden aç. Pivot, ölçek, rig, klip ve URP shader sonucunu sgl-game-qa için kaydet.
