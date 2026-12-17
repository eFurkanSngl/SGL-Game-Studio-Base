# SGL Game Studio Base

Unity proje köküne taşınan 12 Codex becerisi ve 8 boş Markdown şablonu. Her oyun kendi kararlarını, sıradaki işlerini ve öğrenme notlarını tutar. Panel, sunucu, veritabanı ve kişisel Codex ayarı gerekmez.

## Yeni: Game Design

12. beceri [`$sgl-game-design`](.agents/skills/sgl-game-design/SKILL.md), erişebildiği referans oynanışının görüntü ve sesini zaman kodlarıyla inceler. Rakipte gözlemleneni kendi oyununun kararından ayırır. Seninle taş girdisi, desenler ve arka plan gibi seçenekleri tartışır; Oyun Hissi, Görsel ve UI, Mobil Pazarlama için üç ayrı taslak özeti `Docs/SGL/GAME-DESIGN.md` dosyasına hazırlar.

**11 becerili sürümden geçiyorsan:** Güncel paketten aşağıdaki kurulumu tekrar çalıştırabilir veya yalnızca `sgl-game-design` klasörünü ve [yeni şablonu](Docs/SGL/Templates/GAME-DESIGN.template.md) elle ekleyebilirsin. Elle kurulumda `Docs/SGL/GAME-DESIGN.md` yoksa şablondan oluştur. Var olan beceri ve proje notlarını koru.

## İlk kurulum

1. ZIP’i Unity projesinin **dışında** aç. İçindeki `SGL-Game-Studio-Base` klasörünü aç. `.agents` görünmüyorsa gizli öğeleri göster.
2. Hedef, `Assets`, `Packages` ve `ProjectSettings` klasörlerinin birlikte durduğu oyun köküdür. Paketi `Assets` içine veya oyun kökünde fazladan bir paket klasörünün altına koyma.
3. Aşağıdaki Windows kurulumunu **veya** elle aktarımı kullan. Var olan proje belgeleri önceliklidir. Paket README’sini oyun README’sinin üzerine kopyalama.
4. `Docs/SGL/PROJECT.md` içindeki proje kimliğine bu oyuna özgü kısa bir ad ver. İlk sahneyi ve temel döngüyü gerçek kaynaktan doldur. Yer tutucuları proje bilgisi sayma.
5. Codex’te o oyun kökünü aç. Yeni bir sohbet başlat, `$sgl-game-` yazarak becerileri kontrol et. Gerekirse projeyi yeniden aç. Aynı adlı kişisel bir beceri de görünürse kaynağı bu oyunun `.agents/skills` klasörü olanı seç.

### Windows PowerShell ile ekleme

Çıkarılan paket klasöründe PowerShell aç. Aşağıdaki bloğu çalıştırıp sorulduğunda Unity kökünün yolunu tırnaksız yapıştır. Boşluk ve Türkçe harf kullanılabilir. Her oyunda **temiz paketi** kaynak seç. Komut mevcut beceri klasörünü bütünüyle atlar ve mevcut belgeyi korur. `Kept` satırlarını kontrol et. Eksik veya eski beceriyi elle karşılaştır. Bağlantı ya da yeniden yönlendirme kullanan dizinlerde güvenli hedefi doğrulayıp elle aktar.

```powershell
& {
    $ErrorActionPreference = 'Stop'
    $base = (Get-Location).ProviderPath
    $source = Join-Path $base '.agents\skills'
    $templates = Join-Path $base 'Docs\SGL\Templates'
    $skills = @(Get-ChildItem -LiteralPath $source -Directory -Force -Filter 'sgl-game-*')
    if ($skills.Count -ne 12 -or !(Test-Path -LiteralPath $templates -PathType Container)) {
        throw 'Open the extracted SGL-Game-Studio-Base folder first.'
    }
    $target = (Resolve-Path -LiteralPath (Read-Host 'Unity root') -ErrorAction Stop).ProviderPath
    foreach ($name in 'Assets','Packages','ProjectSettings') {
        if (!(Test-Path -LiteralPath (Join-Path $target $name) -PathType Container)) {
            throw "Missing Unity directory: $name"
        }
    }
    foreach ($part in '.agents','.agents\skills','Docs','Docs\SGL','Docs\SGL\Templates') {
        $dir = Join-Path $target $part
        if (Test-Path -LiteralPath $dir) {
            $item = Get-Item -LiteralPath $dir -Force
            if (!$item.PSIsContainer -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
                throw "Check target directory: $part"
            }
        }
    }
    function Add-SglBaseDocument($from,$to) {
        if (Test-Path -LiteralPath $to) { Write-Output "Kept: $to"; return }
        [void][IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($to))
        [IO.File]::Copy($from,$to,$false)
        Write-Output "Added: $to"
    }
    foreach ($s in $skills) {
        $dest = Join-Path $target ('.agents\skills\' + $s.Name)
        if (Test-Path -LiteralPath $dest) { Write-Output "Kept: $dest"; continue }
        foreach ($file in 'SKILL.md','agents\openai.yaml') {
            Add-SglBaseDocument (Join-Path $s.FullName $file) (Join-Path $dest $file)
        }
    }
    foreach ($name in 'AGENTS','PROJECT','DECISIONS','NEXT','LEARNING','GAME-DESIGN','WORK','LEO') {
        $file = "$name.template.md"
        $from = Join-Path $templates $file
        Add-SglBaseDocument $from (Join-Path $target ('Docs\SGL\Templates\' + $file))
        if ($name -eq 'AGENTS') {
            Add-SglBaseDocument $from (Join-Path $target 'AGENTS.md')
        } elseif ($name -notin 'WORK','LEO') {
            Add-SglBaseDocument $from (Join-Path $target ('Docs\SGL\' + $name + '.md'))
        }
    }
}
```

### Elle aktarım ve proje dosyaları

- `.agents/skills/` altındaki 12 klasörden yalnız eksik olanları oyunun aynı yoluna taşı. Her klasörde `SKILL.md` ve `agents/openai.yaml` bulunur.
- `Docs/SGL/Templates/` şablonlarını aynı yola kopyala. Aynı adlı bir hedef varsa koru. Aşağıdaki ilk altı dosyayı ancak hedef yoksa ilgili şablonun kopyasından oluştur. Dolu proje kayıtlarını şablonlara geri yazma.
- Mevcut `AGENTS.md` varsa yalnızca uyumlu maddeleri elle birleştir. `AGENTS.override.md` varsa aynı düzeyde öncelik ondadır. İki dosyayı da ezme.

| Kaynak şablon | Oyun kökündeki hedef ve amaç |
| --- | --- |
| AGENTS.template.md | `AGENTS.md` · kısa çalışma talimatı |
| PROJECT.template.md | `Docs/SGL/PROJECT.md` · kimlik, sahne, oyun döngüsü ve sistem haritası |
| DECISIONS.template.md | `Docs/SGL/DECISIONS.md` · gerekçe ve alternatiflerle teknik kararlar |
| NEXT.template.md | `Docs/SGL/NEXT.md` · öncelik, başarı ölçütü ve kanıt |
| LEARNING.template.md | `Docs/SGL/LEARNING.md` · tarihli öğrenme notları |
| [GAME-DESIGN.template.md](Docs/SGL/Templates/GAME-DESIGN.template.md) | `Docs/SGL/GAME-DESIGN.md` · referans kanıtı, kararlar ve üç devir özeti |
| [WORK.template.md](Docs/SGL/Templates/WORK.template.md) | Araştırma, GDD veya rakip analizi için elle kopyala |
| [LEO.template.md](Docs/SGL/Templates/LEO.template.md) | Öncelik ve sonuç takibi için elle kopyala |

## Aynı oyun, ayrı sohbetler

Ana kod sohbetini sürdürebilirsin. UI çalışması için aynı oyun kökünde **Yeni sohbet** aç ve UI satırını kullan. Öğrenme Günlüğü için yine aynı kökte ayrı bir sohbet açıp ne yaptığını yaz. Yeni sohbetin öteki konuşmanın metnine otomatik eriştiğini varsayma. Ortak dayanak proje dosyalarıdır. Gerekirse ilgili dosya yolunu veya kısa özeti mesajına ekle.

| Sohbet | Kopyalanabilir ilk mesaj |
| --- | --- |
| Kod Mentörü | `$sgl-game-mentor GridManager için önce girdiyi ve veri sahibini konuşalım. Kodu ben anlatınca ilerle.` |
| Geliştirme | `$sgl-game-develop Tahta yeniden oluşturulunca eski hücrelerin kalma nedenini bul, düzelt ve ilgili testi çalıştır.` |
| Review | `$sgl-game-review Mevcut farkı salt okunur incele. Başlatma ve olay aboneliği risklerini dosya ve satırla göster.` |
| Öğrenme Günlüğü | `$sgl-game-journal Bunu yaptım, not al. Tahta yeniden kurulurken eski hücreleri temizledim. Cihazda henüz denemedim.` |
| Game Design | `$sgl-game-design Referans oynanışını zaman koduyla incele. Taş girdisi, ikon/desen ve arka plan için seçenekleri tartışalım; Feel, UI ve Growth için üç taslak devir özeti çıkar.` |
| Mobil Pazarlama | `$sgl-game-growth İlk üç saniye için iki oynanış açılışı öner. Hangi verinin kazananı göstereceğini yaz.` |
| Görsel ve UI | `$sgl-game-ui Seviye HUD’ını dar telefonda incele. Hedef ve hamle sayısı için normal, basılı ve pasif durumları tasarla.` |
| Video ve Ses | `$sgl-game-video Kaydı analiz et. Görüntü ve ses için ayrı zaman kodlarıyla 12 saniyelik bir kurgu planı çıkar.` |
| Blender ve 3D | `$sgl-game-3d Oyun taşı için modelleme planı çıkar. Blender erişimini, pivotu, ölçeği ve aktarım kontrollerini belirt.` |
| Oyun Testi | `$sgl-game-qa Yeniden başlatmayı iki kez dene. Erişebildiğin ortamı ve beklenen ile gözlenen sonucu raporla.` |
| Oyun Hissi | `$sgl-game-feel Taşı bırakma anını incele. Girdi, yerleşme ve başarı geri bildirimini ayırıp tek bir iyileştirme öner.` |
| CI/CD ve Mağaza | `$sgl-game-release Android ve iOS iş akışlarını oku. Build, imza ve mağaza kanıtlarını ayır. Hiçbir iş akışını tetikleme.` |

### Game Design devirleri

Referans gözlemi, kendi oyunumuzun kararı değildir. Tasarım sohbeti erişilen video ve ses kanallarını ayrı kaydeder, önce seçenekleri konuşur ve `Docs/SGL/GAME-DESIGN.md` içinde Feel, UI ve Growth için üç taslak özet hazırlar. Yalnızca kabul edilen karar ve ilgili devir özeti onaylı olur. Ardından yeni bir proje sohbetinde örneğin `$sgl-game-ui Docs/SGL/GAME-DESIGN.md içindeki Görsel ve UI devir özetini oku; yalnızca onaylı kapsamla ilerle.` yazabilirsin. Paket sohbet veya mesaj göndermez.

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

## İzinler ve araçlar

**Review** yalnız okuma talimatıdır. Teknik koruma için ortamın izinlerini kontrol et. CLI’da oyun kökünden `codex --sandbox read-only --ask-for-approval never` ile yeni oturum açıp Review mesajını ver. Bu seçenekler kabuk komutlarını sınırlar. Yazabilen harici bağlantıları ayrıca kapalı tut. Uygulama bu kısıtı sunmuyorsa teknik garantiyi varsayma. Bu paket izin veya model ayarını değiştirmez.

| İş | Gereken erişim | Yoksa alınacak çıktı |
| --- | --- | --- |
| Video ve ses analizi | İlgili kanalı açabilen araç. Astra ancak seçili Codex veya Work yüzeyi bu modeli ve ilgili medya analizini destekliyorsa seçilebilir. | Erişilebilen kare, metin veya transkriptle sınırlı gözlem. Duyulmayan ses ve ölçülmeyen süre açık kalır. |
| Kurgu veya yeni görüntü | Kurgu için kaynak ve çalışan FFmpeg ya da Remotion ortamı. Yeni görüntü için erişilebilir görsel veya video üretim aracı. | Kurgu listesi veya üretim tarifi. Render yok. |
| Blender ve 3D | Blender arayüzü, komutu veya doğrulanmış kontrol bağlantısı. Unity kontrolü için aktarım ortamı. | Modelleme planı veya çalıştırılmamış betik. Model dosyası yok. |
| Oyun testi ve mağaza | Test için uygun build ve kontrol aracı. Teslim için yetkili iş akışı ve mağaza kanıtı. | Test planı veya yapılandırma incelemesi. Cihaz sonucu ve yayın doğrulanmaz. |

Work ve Leo şablonlarında proje, görev, başarı ölçütü ve çıktı bağlantısını doldur. Paylaşmaya yetkili olduğun kısmı ilgili yere elle taşı. Geri gelen kanıtı aynı oyun kökünde değerlendir. Paket hiçbir servise bağlanmaz, anahtar istemez, paylaşım veya dağıtım başlatmaz.

## Resmî başvuru

Codex, çalışma dizininden depo köküne kadar `.agents/skills` dizinlerini tarar. [Beceri keşfi ve açık çağrı](https://developers.openai.com/codex/skills/), [AGENTS.md önceliği](https://developers.openai.com/codex/guides/agents-md/), [CLI izin seçenekleri](https://developers.openai.com/codex/cli/reference/) ve [yerel beceri listesi](https://developers.openai.com/codex/app-server/) için OpenAI belgelerine bak.
