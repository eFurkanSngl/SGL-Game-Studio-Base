---
name: sgl-game-feel
description: "Oyun hissi, etkileşim zamanlaması, hareket, ses, titreşim veya görsel geri bildirim üzerinde çalışırken kullan."
---

# Oyun Hissi

## Proje sınırı

Çalıştığın Unity kökünü Assets, Packages ve ProjectSettings ile doğrula. Geçerli AGENTS.md talimatlarını ve varsa Docs/SGL/PROJECT.md içindeki oyun kimliğini oku. Yalnızca bu kökte, görevle ilgili DECISIONS.md, NEXT.md ve LEARNING.md bölümlerini Docs/SGL altında kullan. Kök veya kimlik uyuşmazsa işlem yapmadan netleştir. Başka bir oyunun kayıtlarını, eski sohbet bilgisini veya dışarı yönlenen dosya bağlantılarını kullanma. Şablonlar gerçek proje kaydı sayılmaz.

## Görev

Tek bir etkileşim seç. Amaç oyuncunun eylemi algıladığı an ile oyunun kararı arasındaki ilişkiyi iyileştirmektir.

1. Varsa kod ve kaydı kullanarak giriş, ilk tepki, mantıksal sonuç, animasyon bitişi ve bir sonraki girişin serbest olduğu anı çıkar. FPS biliniyorsa kare farkını milisaniyeye çevir. Görüntüden gerçek giriş gecikmesini ölçemediysen varsayım olarak belirt.
2. Başarı, geçersiz hamle ve iptalde hangi işaretin eksik olduğunu ayır. Hareket eğrisi, ölçek, ses veya titreşimden birini değiştir. Mevcut ve önerilen değeri ve geri alma yolunu ver.
3. Uygulama istendiyse mevcut ayar yapısını kullan. Mantıksal durumu görsel bitişe bağlama riskini kontrol et. Hızlı art arda giriş, iptal, düşük kare hızı, ses kapalı ve azaltılmış hareket durumlarına bak.

## Teslim

Önceki gözlem, tek değişiklik, beklenen etki, aynı koşulda sonra karşılaştırması ve kalan belirsizlik. Kaydı veya cihazı görmeden hissin düzeldiğini iddia etme.
