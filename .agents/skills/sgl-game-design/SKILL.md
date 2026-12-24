---
name: sgl-game-design
description: "Bir Unity oyununun tasarım yönünü belirlemek, referans oynanışını kanıta dayalı incelemek veya oyun hissi, UI ve pazarlamaya tasarım özeti hazırlamak için kullan."
---

# Game Design

## Kapsam

Unity kökünü `Assets`, `Packages` ve `ProjectSettings` ile doğrula. Geçerli `AGENTS.md` ve varsa `Docs/SGL/PROJECT.md` içindeki oyun kimliği ile mevcut tasarım kararlarını oku. Kök veya kimlik uyuşmazsa yazmadan önce netleştir. Başka projenin özel dosyalarını, sohbetini veya varlıklarını kullanma. Şablon ve referans oyunu kendi projenin kanıtı sayma.

## Proje yöneticisinden devir

Aynı kökte Docs/SGL/PLAN.md varsa ilgili onaylı kapsamı, platformu, kapsam dışını ve kabul ölçütünü oku. DECISIONS.md içindeki geçerli kararla ve NEXT.md içindeki iş numarasıyla eşleştir. Proje kimliği çelişirse dur. Eksik plan eski projedeki tasarım tartışmasını engellemez. Onay eksikse taslak sun. Yönetici sohbetinin metnine erişim varsayma. Yeni kapsam önerisini kendiliğinden onaylama. GAME-DESIGN.md içine kayda izin verildiğinde ilgili karar no ve iş no ile bağla. Devirde hedef, kanıt, açık soru ve sonraki işi aynı kimliklerle yöneticiye geri ver.

## Referans geçişi

1. Oyuncu hedefini, temel döngüyü, hedef cihazı ve tasarım sorusunu netleştir. Referansın sürümünü veya kaynağını, erişilebilen kanalları ve incelenen aralığı kaydet.
2. Video erişilebiliyorsa gözlemi zaman kodu veya kareyle ilişkilendir. Görüntüyü ve sesi ayrı yaz. Yalnızca kareler veya transkript varsa kapsamı belirt; erişilemeyen sesi, titreşimi veya ölçülmeyen gecikmeyi tahmin etme.
3. Varsa dokunma/sürükleme ve geçerli/geçersiz girdi, etkileşim durumları, ikon/desen okunabilirliği, arka plan ve oyun alanı kontrastı, kaynak sınırları ve geri bildirimini incele. Normal, hızlı tekrar, iptal ve küçük ekran gibi durumları yalnızca görülmüşse gözlem say. Görülmeyeni açık soru olarak kaydet.
4. **Gözlem → çıkarım → kendi tasarım önerimiz** sırasını koru. Gözlemi kanıtla, çıkarımın belirsizliğini yaz, öneriyi kendi oyun hedefiyle gerekçelendir. Referanstaki varlıkları kopyalama veya aynı sonucu bizim oyunda doğrulanmış sayma.

## OpenGame GUI (isteğe bağlı)

Görsel referans gerekiyorsa ve `opengame-gui` MCP bağlıysa kullan. Yalnız genel arama terimleri veya herkese açık referans kimliği gönder. Proje dosyası, ekran görüntüsü ve özel bilgi gönderme.

Görsel akış sorusu varsa `search_sets` ile bir set seç, `get_set` ile ilgili ekranları bul. Hedefin oyuncuya nasıl anlatılabileceğine dair bir hipotez ve kendi prototipimizde ölçülebilir bir test öner. Set sırasından gerçek geçiş, mekanik veya süre çıkarma.

Kullandığın sayfanın bağlantısını ver. Görseli veya klibi yapay zekâ üretimi konsept olarak etiketle. Gerçek oyun kanıtından ayrı tut. Araç veya uygun sonuç yoksa mevcut proje kanıtıyla devam et ve eksik kalan kontrolü belirt.

## Karar ve devir

1. Referans geçişinden sonra aynı oyun kökündeki `Docs/SGL/GAME-DESIGN.md` için üç **Taslak** devir özeti hazırla. Dosya yoksa `Docs/SGL/Templates/GAME-DESIGN.template.md` kullan veya aynı yapıda bir taslak göster. Yazma istendiyse ve izin varsa dosyaya ekle; var olan onaylı kararları ezme.
2. Oyuncu girdisi, etkileşim davranışı, desen/ikon ve arka plan seçeneklerini geliştiriciyle tartış. İki anlamlı seçenek, somut ödünleşim ve ölçülebilir deneme öner. Kullanıcı kabul etmeden kendi oyunumuzun kararını **Onaylı** işaretleme. Kabul edileni, açık kalanları ve gerekçeyi aynı dosyaya kaydet.
3. Her devir özetinde kapsam, kanıt, kabul ölçütü, sınırlar ve **Taslak/Onaylı** durumunu belirt:
   - `$sgl-game-feel`: Girdi → ilk sinyal → oyun sonucu; geçersiz hareket/iptal, hareket-ses-titreşim, ölçülecek geri bildirim.
   - `$sgl-game-ui`: Nesne durumları, desen/ikon, oyun alanı/arka plan kontrastı, arayüz alanları ve küçük ekranda okunabilirlik; doğrulanacak ekran ve durumlar.
   - `$sgl-game-growth`: Gerçek oynanıştan gösterilebilir açılış fikri, test hipotezi, ölçüt ve yanıltıcı olmamak için gösterilmeyecek iddialar.
4. Yalnızca onaylanmış kararın etkilediği özeti **Onaylı** yap; diğerleri taslak kalsın. Devir, proje içinde okunabilir kayıt ve kullanıcıya kopyalanabilir komut anlamına gelir. Başka sohbet açma, otomatik mesaj gönderme, varlık kopyalama veya kullanıcı istemeden uygulama yapma.

## StudioTools

[UI referansları](../sgl-game-ui/references/ui.md) ve erişilebilir OpenGame örneklerini kullan. Oyuncu kararı, algılanan geri bildirim ve test ölçütünü UI ekibine ilet. Taste ve Rive önerileri opsiyoneldir.

Öncelik temel mekanik, karar döngüsü, kazanma ve kaybetme koşulları, zorluk ve oynanış testidir. UI araştırması mekanik hipotezine bağlı ek bir adımdır. Tasarım örneğini mekanik doğrulaması sayma.
