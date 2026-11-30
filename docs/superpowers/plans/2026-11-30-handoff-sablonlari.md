# Plan: Handoff şablonları + rol kanıt kuralları (v0.5.0)

Tarih: 2026-11-30 · Dal: `feature/handoff-sablonlari` · Yöntem: subagent-driven
(implementer + reviewer, görev başına taze child; RED→GREEN TDD)

Kaynak: `msitarzewski/agency-agents` (MIT) incelemesi — yalnızca
`strategy/coordination/handoff-templates.md` ve Evidence Collector kanıt
kurallarından uyarlama; 282 ajanlık katalog, kişilik/vibe süsleri ve
multi-tool installer bilinçli olarak alınmadı.

## Görev A — Handoff şablonları

- Yeni `skills/team-protocol/references/handoff-sablonlari.md`:
  1. İnceleme ONAY şablonu (karar, doğrulanan maddeler + kanıt işaretçisi,
     slop denetimi notu, sonraki adım)
  2. İnceleme RET şablonu (bulgu blokları: başlık-şiddet, açıklama, beklenen,
     gerçekleşen, kanıt, düzeltme talimatı, değiştirilecek dosyalar;
     "yalnız listelenen bulguları düzelt" revizyon talimatı; [N]/2 tur sayacı)
  3. Tıkanma / kullanıcıya karar raporu şablonu (2. revizyon turunda hâlâ RET:
     deneme geçmişi, kök neden analizi, karar seçenekleri, etki, karar sorusu)
- `skills/team-protocol/SKILL.md`: Fix Loop kuralları'na tek cümlelik bağlantı
- `tests/test_skill.py`: needle testleri (RED→GREEN)

## Görev B — Rol sözleşmesi ekleri

`skills/team-protocol/references/rol-sozlesmeleri.md` içinde yalnızca iki
sözleşme genişletilir:

- inceleleyen: her bulguda **Neden** (gerekçe) zorunluluğu; damlatma yasağı
  (tüm bulgular tek raporda); bulgu kalıbı (şiddet-başlık → açıklama → neden →
  düzeltme → kanıt)
- doğrulayıcı: görünüm ≠ davranış (ekran görüntüsü tek başına davranış kanıtı
  değildir; assertion / kayıtlı çıktı / iz gerekir); kapsam boşluğu listelemesi;
  kota yasağı (bulgu uydurma / sonucu şişirme yok, sıfır tekrarlanabilir bulgu
  geçerli sonuçtur)
- `tests/test_skill.py`: bölüm-kapsamlı needle testleri (RED→GREEN)

Kısıt: mevcut `test_rol_sozlesmeleri_nine_five_block_contracts` pin'i gereği
yeni metin 9 rol adının küçük harfli geçişinden kaçınır; beş blok başlığı 9'ar
olarak kalır; mevcut testler zayıflatılmaz.

## Görev C — Release (orkestratörde)

- Bütün-dal incelemesi (taze reviewer) → temizse merge `main`
- Release commit'i (tek commit): `plugin.yaml` 0.5.0 + `tests/test_skeleton.py`
  pin `== "0.5.0"` + README'ye tek cümle + bu plan dokümanı
- Tam suite o commit state'inde yeşil → tag `v0.5.0` → push

## Kabul ölçütleri

- Her görev: RED izlenmiş, iğne testleri GREEN, tam suite yeşil, commit SHA
  raporlu, reviewer ONAY'ı alınmış
- Fix döngüsü en fazla 2 revizyon; kalan RET'ler kullanıcıya raporlanır
