# SGL StudioTools

Oyun tarafında mevcut 13 proje rolü korunur. [UI kaynakları](../.agents/skills/sgl-game-ui/references/ui.md) UI ve Game Design içindir. [Web ve portföy](References.md) ayrı tutulur. Growth mağaza ekranlarını, 3D mobil FBX teslimini, Video reklam briefini, QA import ve render kanıtlarını yönetir. Ana Install.ps1 mevcut oyun dosyalarını güncellemez. Daha önce kurulu projelerde altı değişikliği karşılaştırarak birleştirin.

## Kurulum seçenekleri

Python 3.11 ve Git ile depo kökünden çalıştırın. Varsayılan kurulum ağ kullanmaz. Kaynak indiren seçenekler GitHub erişimi ve disk alanı gerektirir. Harici projelerin betikleri ve modelleri çalıştırılmaz. Codex'i yeniden başlatmadan önce üçüncü taraf talimatlarını inceleyin.

| Komut | Kapsam |
|---|---|
| `python -I StudioTools/install.py` | Yalnız Animation Studio, çevrimdışı |
| `python -I StudioTools/pack.py` | Animation Studio ve Web/App yönlendiricileri |
| `python -I StudioTools/pack.py --pack web` | Web/App, Taste, frontend-design, Scroll Craft, App Store Screenshots ve Figma to Code |
| `python -I StudioTools/pack.py --pack animation` | Tek yönlendirici ve on özgün Blender uzmanı |
| `python -I StudioTools/pack.py --pack games` | Taste, mağaza, Vibe, procedural, model ve rig yardımcıları |
| `python -I StudioTools/pack.py --pack all` | 21 sabit sürüm arşivi ve 18 beceri klasörü |
| `python -I StudioTools/pack.py --pack all --tile-clubs "PROJE_KÖKÜ"` | Tam paket ve yalnız Tile Clubs için Rive 0.6.1 manifest kaydı |

Unity kapalıyken gerçek kök dizini verin. TileMatch ürün adı yalnız Tile Clubs 2 klasöründe kabul edilir. [Rive](https://github.com/rive-app/rive-unity/tree/b2c19c636d5b98af539dcf7abb94c83f280633d4/package) Shader Graph 14.0.11 gerektirir. Kurucu manifest yedeği alır. Farklı Rive veya uyumsuz ana render paketi varsa durur. Unity yeniden açıldığında paket çözümlemesini, örnek .riv durum geçişlerini ve Android performansını test edin. Manifest kaydı başarılı runtime testine eşdeğer değildir.

Ana 13 rol proje içinde kalır. Yardımcılar CODEX_HOME/skills dizinindedir. Mevcut farklı dosyalar korunur ve çakışma bildirilir. Yarım kalan kurulumda başarılı adımlar korunur. LFS içerikleri, npm bağımlılıkları, Blender eklentilerini etkinleştirme ve MCP ayarları kapsam dışıdır. Tripo yetkilendirmesini kullanıcı yönetir.

- `$sgl-game-design Tile Clubs için üç hamlelik mekanik testi hazırla.`
- `$sgl-game-growth App Store Screenshots ile iki yerelleştirilmiş taslak öner.`
- `$sgl-animation-studio Oyun kaydından 15 saniyelik çekim planı hazırla.`
- `$sgl-web-app Mobil üyelik akışını klavye ve hata durumlarıyla denetle.`

[Animation Studio](sgl-animation-studio/SKILL.md) mevcut 29 film ve ComfyUI becerisini göreve göre çağırır. [Web/App](sgl-web-app/SKILL.md) oyun rollerinden bağımsızdır. `python -I StudioTools/test_pack.py` geçici yerel Git örnekleriyle kurulum mantığını sınar.

## Kaynak incelemesi


Önceki b13c28b kurucusu hareketli dallar, doğrulanmamış yerel kopyalar ve toplu klasör kopyalama kullanıyordu. Aşağıdaki sürümlerde SKILL.md ve belirtilen çalıştırma gereksinimleri statik olarak tarandı. Bağımlılıkların tüm kodu incelenmedi. Harici kaynaklar yalnız seçilen paketle indirilir. Üçüncü taraf lisansları kendi kaynaklarında geçerlidir.

- [taste-skill](https://github.com/Leonxlnx/taste-skill/blob/bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb/skills/taste-skill/SKILL.md) — MIT, Node gate
- [frontend-design](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/frontend-design/SKILL.md) — web, kapsam dışı
- [scroll-craft](https://github.com/nateherkai/scroll-craft/blob/75d81f74e83692add18cd7a8a8e078b8a887a579/plugins/nateherk-design/skills/scroll-craft/SKILL.md) — MIT, Node ve dış API
- [app-store-screenshots](https://github.com/ParthJadhav/app-store-screenshots/blob/4214aa67f1648c58da137b09f69288c23d97fe18/skills/app-store-screenshots/SKILL.md) — MIT, Next.js ve proje yazma
- [figma-to-code](https://github.com/bernaferrari/FigmaToCode/blob/d279a7149cc305da2b8fad8072b7a230068a0395/apps/web/public/agents/figma-to-code/SKILL.md) — GPLv3, web SDK
- [vibe-3d-router](https://github.com/TripoGrowthLab/vibe-3d-router/blob/ce982d523c6a48bbfbbd5e5319e38c4d59cdb3f8/skills/vibe-3d-router/SKILL.md) — MIT, Tripo kredileri
- [procedural-blender-animation](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/procedural-blender-animation/SKILL.md) — MIT, Python kontrolleri
- [three-d-modeling](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/three-d-modeling/SKILL.md) — MIT, shell referans üretimi
- [three-d-rigging](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/three-d-rigging/SKILL.md) — MIT, rig Python
- [three-d-body-animation](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/three-d-body-animation/SKILL.md) — MIT, hareket betikleri
- [three-d-hands-contacts](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/three-d-hands-contacts/SKILL.md) — MIT, temas betikleri
- [three-d-staging](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/three-d-staging/SKILL.md) — MIT, sahneleme
- [three-d-mise-en-scene](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/three-d-mise-en-scene/SKILL.md) — MIT, kurgu betikleri
- [three-d-lookdev](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/three-d-lookdev/SKILL.md) — MIT, ışık ve materyal
- [three-d-quality-review](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/three-d-quality-review/SKILL.md) — MIT, kalite incelemesi
- [three-d-finishing](https://github.com/remi-kailli/blender-procedural-animation-skill/blob/16b6356e1cfce6bfeaebd9803567fe7d3910c2fa/skills/three-d-finishing/SKILL.md) — MIT, kodlama betikleri

Blender kaynak paketindeki marka ve grafikler MIT kapsamına dahil değildir.

## Bekleyen araçlar

- [Arminando/GameRig](https://github.com/Arminando/GameRig/tree/f5529583aae75c304f70cc258a341fa1e51cea6b) — Blender 4.5.4 bildirimi. Lisans ve 5.1 testi açık.
- [EatTheFuture/camera_shakify](https://github.com/EatTheFuture/camera_shakify/tree/a59d9f91dd899dd5e8539dec1e7d5d2c69516920) — GPLv3 kod ve CC0 veri. Blender 4.4+ için 5.1 testi açık.
- [VAST-AI-Research/TripoSG](https://github.com/VAST-AI-Research/TripoSG/tree/a2fce33522cebc080247ad35ab811aeeedc19581) — MIT çekirdek, CUDA 8 GB. RMBG ve FlashVDM ayrı koşullar.
- [Stability-AI/stable-fast-3d](https://github.com/Stability-AI/stable-fast-3d/tree/ff21fc491b4dc5314bf6734c7c0dabd86b5f5bb2) — Stability Community License. Ticari koşullar, ağırlık erişimi ve GPU uyumu kontrol edilmeli.
- [Tripo-Developer/Tripo-Studio-MCP](https://github.com/Tripo-Developer/Tripo-Studio-MCP/tree/8f3e69a631a47b9ff9b9b80918e7af49536d7519) — Kişisel OAuth https://msapi.tripo3d.ai/mcp üzerinden. Basic kredi kullanır. Ücretsiz deneme varsayma.

Blender kontrolü için mevcut sunucunun araç listesini ve salt okunur sahne bilgisini doğrula. Kayıt tek başına sağlık kanıtı değildir.
