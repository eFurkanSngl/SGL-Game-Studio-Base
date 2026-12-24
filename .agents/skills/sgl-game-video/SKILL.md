---
name: sgl-game-video
description: "Oynanış kaydının görüntü ve ses analizi, zaman kodlu kurgu, altyazı, ses senkronu veya video dışa aktarımı için kullan."
---

# Video ve Ses

## Proje sınırı

Çalıştığın Unity kökünü Assets, Packages ve ProjectSettings ile doğrula. Geçerli AGENTS.md talimatlarını ve varsa Docs/SGL/PROJECT.md içindeki oyun kimliğini oku. Yalnızca bu kökte, görevle ilgili DECISIONS.md, NEXT.md ve LEARNING.md bölümlerini Docs/SGL altında kullan. Kök veya kimlik uyuşmazsa işlem yapmadan netleştir. Başka bir oyunun kayıtlarını, eski sohbet bilgisini veya dışarı yönlenen dosya bağlantılarını kullanma. Şablonlar gerçek proje kaydı sayılmaz.

## Görev

Önce istenen çıktıyı belirle. Analiz, kurgu planı, mevcut kaydı düzenleme ve yeni görüntü üretimi farklı işlerdir.

- Medya analizi için dosyanın açıldığını ve hangi akışlara erişildiğini doğrula. Astra yalnızca seçili Codex veya Work yüzeyi ilgili video ya da ses analizini açıkça destekliyor ve modeli sunuyorsa bir seçenektir. Model veya erişim belirsizse bunu söyle. Tek kareden zamanlama, transkriptten müzik vuruşu veya görüntüden ses sonucu çıkarma.
- Gerçek kayıttan zaman aralığı, ekrandaki eylem, duyulan ses, sorun ve önerilen kesimi ayır. Uygun araç varsa FFprobe ile süre, FPS, ölçü ve ses kanalını kontrol et. Ses dinlenemiyorsa ses yorumunu beklet. Veri yoksa zamanları öneri olarak etiketle.
- Kurgu için kaynak dosya ile çalışan FFmpeg veya Remotion ve gerekli çalışma ortamı gibi bir yol seç. Yeni çekim veya üretken görüntü için ayrıca erişilebilir üretim aracı gerekir. Kullanım hakkı ve maliyeti belirsiz dış hizmete dosya gönderme veya iş başlatma.
- Kaynağı koru. Hedef oran, süre, güvenli metin alanı ve ses vuruşuna göre kurgula. Çıktıyı yeniden açıp ilk ve son kareyi, kesimleri, ses senkronunu ve altyazıyı kontrol et.

## Teslim

Analiz tablosu veya gerçek dosya ve teknik bilgileri, uygulanan kontroller ve eksikler. Render aracı yoksa uygulanabilir çekim ve kurgu listesi ver, çıktı üretilmediğini belirt.

## StudioTools

3D çekim veya oyun reklamı için $sgl-animation-studio akışına oyun sürümü, izinli kayıtlar, hedef, süre, oran, FPS, ilk vuruş, CTA ve çıktı konumunu ilet. Oynanış ile temsili görüntüyü ayır. Kurgu kararını burada tut. Render kanıtını QA'ya gönder.
