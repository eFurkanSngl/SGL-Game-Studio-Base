---
name: sgl-game-ui
description: "Unity için özgün 2D sprite, görsel stil, ikon seti, menü ve HUD üretimi veya değerlendirmesinde kullan."
---

# Görsel ve UI

## Proje sınırı

Çalıştığın Unity kökünü Assets, Packages ve ProjectSettings ile doğrula. Geçerli AGENTS.md talimatlarını ve varsa Docs/SGL/PROJECT.md içindeki oyun kimliğini oku. Yalnızca bu kökte, görevle ilgili DECISIONS.md, NEXT.md ve LEARNING.md bölümlerini Docs/SGL altında kullan. Kök veya kimlik uyuşmazsa işlem yapmadan netleştir. Başka bir oyunun kayıtlarını, eski sohbet bilgisini veya dışarı yönlenen dosya bağlantılarını kullanma. Şablonlar gerçek proje kaydı sayılmaz.

## Görev

Ekranın oyuncuya hangi kararı verdirdiğini belirle. İlgili prefab, ekran görüntüsü veya stil örneği üzerinden piksel boyu, kamera, ışık ve kontrastı çıkar.

1. Aynı türde bir referans erişilebiliyorsa Game UI Database (https://www.gameuidatabase.com/) gibi bir kaynaktan yalnız kompozisyon, bilgi hiyerarşisi ve etkileşimi incele. Erişim yoksa mevcut ekranla devam et. Özgün silüet ve yüzey dili kur.
2. Ana nesnenin büyük ve küçük formlarını, yüzey malzemesini, ışık yönünü, kenar vurgusunu ve temas gölgesini tarif et. Oyunun kendi paletini izle. Yakın detay, gerçek oyun boyu ve küçük önizlemede okunurluğu ayrı kontrol et.
3. HUD için safe area, uzun çeviri, renk dışında durum ipucu, normal/basılı/pasif durum ve hedef cihazda dokunma alanını ele al. Yerelleştirilebilir metni görselden ayır. Atlas boşluğu, PPU, pivot ve gerekiyorsa 9-slice sınırlarını ver.
4. Üretim istenirse çalışan bir görsel üretici veya çizim aracıyla ana varlığı çıkar. Saydam kenarı açık ve koyu fonda kontrol et. Animasyon varsa ortak pivot ve kare kaymasını incele.

## OpenGame GUI (isteğe bağlı)

Görsel referans gerekiyorsa ve `opengame-gui` MCP bağlıysa kullan. Yalnız genel arama terimleri veya herkese açık referans kimliği gönder. Proje dosyası, ekran görüntüsü ve özel bilgi gönderme.

HUD veya menü için `search_screens` ile ara, `get_screen` ile en fazla iki adayı incele. Bilgi sırasını karşılaştır. Dikey ekranda oyun alanını koruyarak bir yerleşim öner ve küçük ekranda nasıl sınanacağını yaz.

Kullandığın sayfanın bağlantısını ver. Görseli veya klibi yapay zekâ üretimi konsept olarak etiketle. Gerçek oyun kanıtından ayrı tut. Araç veya uygun sonuç yoksa mevcut proje kanıtıyla devam et ve eksik kalan kontrolü belirt.

## Teslim

Dosya, hedef ölçü, varyantlar, katmanlar ve Unity içe aktarma ayarları. Uygun araç yoksa sanat tarifi ve teknik şartname ver. Kaydedilmiş görseli ve Unity’de doğrulanan sonucu ayrı bildir.

## StudioTools

[UI kaynakları](references/ui.md) içinden ekranın amacına göre iki örnek seç. OpenGame ile mekanik ve geri bildirim uyumuna bak. Taste (design-taste-frontend) varsa yalnız görsel hiyerarşiyi değerlendir. Rive yalnız mevcut runtime ve cihaz bütçesi uygunsa kullanılabilir. Varsayılan olarak mevcut Unity bileşenlerini koru.

$design-taste-frontend ile yalnız görsel eleştiri al. Rive kullanılacaksa önce ayrı sahnede .riv yükleme, durum geçişleri, UI ölçekleme ve Android kare süresi ölç. Mevcut DOTween davranışlarını koru.
