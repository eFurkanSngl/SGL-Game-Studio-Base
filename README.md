# SGL Game Studio Base

Unity proje köküne taşınan 13 Codex becerisi ve 9 boş Markdown şablonu. Her oyun kendi kararlarını, sıradaki işlerini ve öğrenme notlarını tutar. Panel, sunucu, veritabanı ve kişisel Codex ayarı gerekmez.

## Proje Yöneticisi ve Game Design

İlk sohbeti [Proje Yöneticisi](.agents/skills/sgl-game-manager/SKILL.md) ile aç. “Yeni oyuna başlıyoruz” yaz. Yönetici oyuncunun ilk kararını sorar. Kapsamı, ilk sürümün başarı ölçütünü ve yayın hedefini birlikte netleştir. Onayladığın kapsam [PLAN.md](Docs/SGL/Templates/PLAN.template.md) içinde, ilgili kararlar DECISIONS.md içinde kalır.

Aynı Unity kökünde ayrı bir sohbet aç. `$sgl-game-design Onaylı planı oku. İlk mekaniği ve testini birlikte tasarlayalım.` yaz. [Game Design](.agents/skills/sgl-game-design/SKILL.md) onaylı kapsamı ve NEXT.md içindeki işi okuyup referans gözlemlerini tasarım kararlarından ayırır. Oyun Hissi, UI ve Pazarlama için ayrı devir özetleri [GAME-DESIGN.md](Docs/SGL/Templates/GAME-DESIGN.template.md) içinde tutulur. Uzmanlar diğer sohbetlerin mesajlarını otomatik olarak almaz.

**11 veya 12 becerili sürümden geçiş** — Kurulumu yeniden çalıştır. Mevcut becerileri ve notları korur. Eski AGENTS.md varsa ortak plan bölümünü karşılaştırarak ekle veya yönetici ve tasarım sohbetlerini yukarıdaki açık komutlarla başlat. Eski Game Design klasörü de korunur. Bu durumda komutta açıkça Docs/SGL/PLAN.md, DECISIONS.md ve NEXT.md okumasını iste.

## İlk kurulum

1. ZIP’i Unity projesinin **dışında** aç. İçindeki `SGL-Game-Studio-Base` klasörünü aç. `.agents` görünmüyorsa gizli öğeleri göster.
2. Hedef, `Assets`, `Packages` ve `ProjectSettings` klasörlerinin birlikte durduğu oyun köküdür. Paketi `Assets` içine veya oyun kökünde fazladan bir paket klasörünün altına koyma.
3. Aşağıdaki Windows kurulumunu **veya** elle aktarımı kullan. Var olan proje belgeleri önceliklidir. Paket README’sini oyun README’sinin üzerine kopyalama.
4. İlk sohbette yöneticiyle benzersiz proje kimliğini belirle. İlk sahneyi gerçek kaynaktan doğrula.
5. Codex’te o oyun kökünü aç. Yeni bir sohbet başlat, `$sgl-game-` yazarak becerileri kontrol et. Gerekirse projeyi yeniden aç. Aynı adlı kişisel bir beceri de görünürse kaynağı bu oyunun `.agents/skills` klasörü olanı seç.

### Windows PowerShell ile ekleme

Çıkarılan paket klasöründe PowerShell aç. Aşağıdaki komutu çalıştır, sorulduğunda Unity kökünü yaz. Kurulum var olan dosyaları ve aynı isimli beceri klasörlerini atlar. Kept satırlarını kontrol et.

```powershell
.\Install.ps1
```

## İlk sohbet

Yeni oyun kökünü Codex’te açıp “Yeni oyuna başlıyoruz” yaz. Yönetici tek soruyla başlar. Açık çağrı için `$sgl-game-manager Planı birlikte dolduralım.` kullan. Var olan AGENTS.md veya AGENTS.override.md korunur. Bu durumda açık komut kullan veya yeni AGENTS şablonundaki ortak plan bölümünü uyumluluğunu inceleyerek birleştir.

1. Fikri tartış. Bölüm özetini kontrol et. “Taslak kaydet” ile “Onayladım, kaydet” ayrı durumlardır. Kaydedilmeyen sohbet başka oturuma taşınmaz.
2. `$sgl-game-manager Kaldığımız sorudan devam edelim.` ile görüşmeyi sürdür. Yayın kanalı, ilk tarih ve yeni tahmini ayrı tut. Plan onayı yayın başlatmaz.
3. Aynı oyun kökünde uzman sohbeti aç. Örnek komut: `$sgl-game-qa NEXT.md içindeki ilk QA işini ve PLAN.md kabul ölçütünü incele.` Çıktıyı iş numarasıyla yöneticiye getir. Diğer sohbetler otomatik olarak başlatılmaz.
4. `$sgl-game-manager Son testin kanıtını değerlendir, sonraki tek işi öner.` ile planı gözden geçir. Bir işin bitmesi tüm sürümün hazır olduğu anlamına gelmez.

### Elle aktarım ve proje dosyaları

- `.agents/skills/` altındaki 13 klasörden yalnız eksik olanları oyunun aynı yoluna taşı. Her klasörde `SKILL.md` ve `agents/openai.yaml` bulunur.
- `Docs/SGL/Templates/` şablonlarını aynı yola kopyala. Aynı adlı bir hedef varsa koru. Aşağıdaki ilk yedi dosyayı ancak hedef yoksa ilgili şablonun kopyasından oluştur. Dolu proje kayıtlarını şablonlara geri yazma.
- Mevcut `AGENTS.md` varsa yalnızca uyumlu maddeleri elle birleştir. `AGENTS.override.md` varsa aynı düzeyde öncelik ondadır. İki dosyayı da ezme.

| Kaynak şablon | Oyun kökündeki hedef ve amaç |
| --- | --- |
| AGENTS.template.md | `AGENTS.md` · kısa çalışma talimatı |
| PROJECT.template.md | `Docs/SGL/PROJECT.md` · kimlik, sahne, oyun döngüsü ve sistem haritası |
| DECISIONS.template.md | `Docs/SGL/DECISIONS.md` · gerekçe ve alternatiflerle teknik kararlar |
| NEXT.template.md | `Docs/SGL/NEXT.md` · öncelik, başarı ölçütü ve kanıt |
| LEARNING.template.md | `Docs/SGL/LEARNING.md` · tarihli öğrenme notları |
| PLAN.template.md | `Docs/SGL/PLAN.md` · görüşme, kapsam, takvim, QA ve yayın |
| GAME-DESIGN.template.md | `Docs/SGL/GAME-DESIGN.md` · tasarım kararları ve devir özetleri |
| [WORK.template.md](Docs/SGL/Templates/WORK.template.md) | Araştırma, GDD veya rakip analizi için elle kopyala |
| [LEO.template.md](Docs/SGL/Templates/LEO.template.md) | Öncelik ve sonuç takibi için elle kopyala |

## Aynı oyun, ayrı sohbetler

Ana kod sohbetini sürdürebilirsin. UI çalışması için aynı oyun kökünde **Yeni sohbet** aç ve UI satırını kullan. Öğrenme Günlüğü için yine aynı kökte ayrı bir sohbet açıp ne yaptığını yaz. Yeni sohbetin öteki konuşmanın metnine otomatik eriştiğini varsayma. Ortak dayanak proje dosyalarıdır. Gerekirse ilgili dosya yolunu veya kısa özeti mesajına ekle.

| Sohbet | Kopyalanabilir ilk mesaj |
| --- | --- |
| Proje Yöneticisi | `$sgl-game-manager Yeni oyuna başlıyoruz. Planı birlikte dolduralım.` |
| Oyun Tasarımı | `$sgl-game-design İlk oynanabilir sürümde oyuncunun kararını tartışalım.` |
| Kod Mentörü | `$sgl-game-mentor GridManager için önce girdiyi ve veri sahibini konuşalım. Kodu ben anlatınca ilerle.` |
| Geliştirme | `$sgl-game-develop Tahta yeniden oluşturulunca eski hücrelerin kalma nedenini bul, düzelt ve ilgili testi çalıştır.` |
| Review | `$sgl-game-review Mevcut farkı salt okunur incele. Başlatma ve olay aboneliği risklerini dosya ve satırla göster.` |
| Öğrenme Günlüğü | `$sgl-game-journal Bunu yaptım, not al. Tahta yeniden kurulurken eski hücreleri temizledim. Cihazda henüz denemedim.` |
| Mobil Pazarlama | `$sgl-game-growth İlk üç saniye için iki oynanış açılışı öner. Hangi verinin kazananı göstereceğini yaz.` |
| Görsel ve UI | `$sgl-game-ui Seviye HUD’ını dar telefonda incele. Hedef ve hamle sayısı için normal, basılı ve pasif durumları tasarla.` |
| Video ve Ses | `$sgl-game-video Kaydı analiz et. Görüntü ve ses için ayrı zaman kodlarıyla 12 saniyelik bir kurgu planı çıkar.` |
| Blender ve 3D | `$sgl-game-3d Oyun taşı için modelleme planı çıkar. Blender erişimini, pivotu, ölçeği ve aktarım kontrollerini belirt.` |
| Oyun Testi | `$sgl-game-qa Yeniden başlatmayı iki kez dene. Erişebildiğin ortamı ve beklenen ile gözlenen sonucu raporla.` |
| Oyun Hissi | `$sgl-game-feel Taşı bırakma anını incele. Girdi, yerleşme ve başarı geri bildirimini ayırıp tek bir iyileştirme öner.` |
| CI/CD ve Mağaza | `$sgl-game-release Android ve iOS iş akışlarını oku. Build, imza ve mağaza kanıtlarını ayır. Hiçbir iş akışını tetikleme.` |

### “Bunu yaptım, not al” dediğimde

Günlük becerisi değişikliği anlayabiliyorsa yazma izniyle **yalnız o oyunun** `Docs/SGL/LEARNING.md` dosyasının sonuna bir kayıt ekler. Var olan kayıtları değiştirmez. Başka sohbette kaldığı için hangi iş olduğu anlaşılmıyorsa önce bir açıklama ister. Kullanıcının anlatımıyla kendi yorumunu ayırır. Kaydedemezse taslağı gösterir. Örnek kayıt aşağıdaki gibidir.

> **[Tarih] · [Oyun kimliği] · Tahta · Uygulama**
>
> **Kendi anlatımım** — Tahta yeniden kurulurken eski hücreleri temizledim. Cihazda henüz denemedim.  
> **Aldığım yardım ve gerekçem** — Belirtilmedi.  
> **Kanıt** — Kullanıcı beyanı. Kod doğrulanmadı.  
> **Test** — Cihazda denenmedi.  
> **Mentör değerlendirmesi** — Tekrar kurulumda hücre sayısı kontrol edilebilir.  
> **Açık soru** — İkinci kurulumda eski hücrelerin kalmadığını nasıl gösterirsin?

Sonra `$sgl-game-journal Bu projedeki tahta kararlarım zamanla nasıl değişti?` diye sor. Geçmiş sorgusu dosyayı değiştirmez. Yeni bir oyuna geçerken temiz ZIP’i kullan, farklı kimlik ver ve yeni sohbet aç. Diğer oyunun doldurulmuş belgelerini veya sohbet geçmişini aktarma. Bu bir çalışma kuralıdır. Teknik dosya izolasyonu için Codex’in açık klasör ve izin kapsamını ayrıca kontrol et.

## OpenGame GUI ile görsel araştırma

[OpenGame GUI](https://opengame.io/gui) isteğe bağlı bir referans kaynağıdır. UI/UX yerleşimleri karşılaştırır, Game Design bir fikri prototip testine dönüştürür, Marketing iki açılış tasarlar. QA yalnız seçilmiş referanstan kontrol maddesi çıkarır. Kabul ölçütünü proje belirler. Yapay zekâyla üretilen örnekler gerçek oynanış veya test kaydı sayılmaz.

Kurulum betiği MCP ayarlarını değiştirmez. Bağlamak için Codex kullanıcı ayarlarında (`~/.codex/config.toml`) aşağıdaki bölümü bir kez tanımla. Herkese açık aramalar anahtar gerektirmez. Bu ayar kullanıcı düzeyindedir. Dört becerinin kullanım talimatı teknik erişim kısıtlaması sağlamaz.

```toml
[mcp_servers.opengame-gui]
url = "https://gui.opengame.io/mcp"
```

Yeni oturumda `$sgl-game-ui OpenGame ile iki puzzle HUD örneği bul. Kaynak bağlantılarını ve dikey ekran için tek yerleşim önerini ver.` diyerek dene. Bağlantı yoksa beceriler proje içindeki örneklerle devam eder. [Araç listesi ve kullanım koşulları](https://github.com/opengamehq/game-ui-database)

Mevcut projelerde `Install.ps1` kurulu becerileri korur. `.agents/skills/` altında `sgl-game-ui`, `sgl-game-design`, `sgl-game-growth` ve `sgl-game-qa` klasörlerindeki `SKILL.md` dosyalarının OpenGame bölümlerini yerel değişikliklerini koruyarak birleştir.

## İzinler ve araçlar

**Review** yalnız okuma talimatıdır. Teknik koruma için ortamın izinlerini kontrol et. CLI’da oyun kökünden `codex --sandbox read-only --ask-for-approval never` ile yeni oturum açıp Review mesajını ver. Bu seçenekler kabuk komutlarını sınırlar. Yazabilen harici bağlantıları ayrıca kapalı tut. Uygulama bu kısıtı sunmuyorsa teknik garantiyi varsayma. Bu paket izin veya model ayarını değiştirmez.

| İş | Gereken erişim | Yoksa alınacak çıktı |
| --- | --- | --- |
| Video ve ses analizi | İlgili kanalı açabilen araç. Astra ancak seçili Codex veya Work yüzeyi bu modeli ve ilgili medya analizini destekliyorsa seçilebilir. | Erişilebilen kare, metin veya transkriptle sınırlı gözlem. Duyulmayan ses ve ölçülmeyen süre açık kalır. |
| Kurgu veya yeni görüntü | Kurgu için kaynak ve çalışan FFmpeg ya da Remotion ortamı. Yeni görüntü için erişilebilir görsel veya video üretim aracı. | Kurgu listesi veya üretim tarifi. Render yok. |
| Blender ve 3D | Blender arayüzü, komutu veya doğrulanmış kontrol bağlantısı. Unity kontrolü için aktarım ortamı. | Modelleme planı veya çalıştırılmamış betik. Model dosyası yok. |
| Oyun testi ve mağaza | Test için uygun build ve kontrol aracı. Teslim için yetkili iş akışı ve mağaza kanıtı. | Test planı veya yapılandırma incelemesi. Cihaz sonucu ve yayın doğrulanmaz. |

Work ve Leo şablonlarında proje, görev, başarı ölçütü ve çıktı bağlantısını doldur. Paylaşmaya yetkili olduğun kısmı ilgili yere elle taşı. Geri gelen kanıtı aynı oyun kökünde değerlendir. Kurulum hiçbir servise bağlanmaz, anahtar istemez, paylaşım veya dağıtım başlatmaz.

## Resmî başvuru

Codex, çalışma dizininden depo köküne kadar `.agents/skills` dizinlerini tarar. [Beceri keşfi ve açık çağrı](https://developers.openai.com/codex/skills/), [AGENTS.md önceliği](https://developers.openai.com/codex/guides/agents-md/), [CLI izin seçenekleri](https://developers.openai.com/codex/cli/reference/) ve [yerel beceri listesi](https://developers.openai.com/codex/app-server/) için OpenAI belgelerine bak.

## [StudioTools](StudioTools/README.md)

13 proje rolüne bağlı UI, modelleme ve video kaynakları ile isteğe bağlı tek animasyon yönlendiricisi. Game Design mekanikleri ve zorluk eğrisini yönetir. UI için Taste ve Rive, Growth için App Store Screenshots isteğe bağlıdır. Video, oyun reklamını Animation Studio'ya devreder. [Paket seçenekleri](StudioTools/README.md) içinde web ve uygulama tasarımı ayrı kurulur.
