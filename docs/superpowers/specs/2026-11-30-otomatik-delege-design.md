# Tasarım: Otomatik Delege (gündelik sohbet) — software-team v0.4.0

Tarih: 2026-11-30 · Durum: **kullanıcı onaylı** (Selçuk ÇALIŞKAN — "onaylıyorum")

## Niyet ve neden

Gündelik sohbette (yalnız yazılım akışlarında değil) orkestratör işi doğru role
otomatik dağıtmalı: doğru beyin doğru işi yapar, işler ofiste görünür kalır,
hafıza döngüsü daha çok birikim toplar. Bugünkü boşluk mekanizmada değil
(rol→iş eşlemesi ve dispatch kuralları var), **tetikleyicide**: gündelik sohbette
iş orkestratörde kalıyor. Kullanıcı önceliği: maliyet değil, daha çok görüş,
daha zeki kararlar, daha çok birikim — ama sohbet ritmi de korunmalı (eşik B).

## Hedefler

1. **Ön kapı sınıflandırması:** her kullanıcı mesajı SOHBET / ARAMA / GÖREV /
   BELİRSİZ etiketlerinden birine düşer; BELİRSİZ = delege yok, tek netleştirme
   sorusu (varsayım yasağının operasyonel karşılığı).
2. **Boyut merdiveni S/M/L/XL:** S = tek çocuk tek tur; M = +ikinci görüş;
   L = keşif→üretim→inceleme zinciri; XL = L + paralel fan-out (≤4). S işe XL
   zincir yasak; büyütme serbest, küçültme gerekçeli.
3. **Delege zarfı:** her dağıtım = alıcı + iş tipi + beklenen çıktı şablonu +
   kabul kriteri. Alıcısı/çıktısı yazılmayan dağıtım yapılmaz.
4. **Çıktı iskeleti:** Özet (≤5 satır) · Bulgular (kanıt yoluyla) · Öğrenimler ·
   Açık Sorular (cevaplanmadan ilerlenmez) · Sonraki adım.
5. **İnceleme kapısı:** numaralı bulgular + tek satır ONAY/RET; self-review yasak;
   en fazla 2 revizyon turu; çözülemeyenler kullanıcıya raporlanır.
6. **Tıkanma dedektörü:** aynı bulgu/komut 2. tekrar → "farklı yaklaş"; 3. →
   çocuk durdurulur + kullanıcıya tek satır tıkanma bildirimi.
7. **Sınırlar:** fan-out ≤4 (config'deki `max_concurrent_children` ile aynı),
   çocuk çocuk açmaz (`max_spawn_depth: 1` ile aynı), her dağıtımda maliyet
   sınıfı etiketi (hafif/orta/ağır).

## Non-goals

- Kod/hook değişikliği YOK — yalnızca SKILL.md kuralları + test needle'ları.
- Faz 2 (kapsam dışı): rol abonelik etiketleri (cause_by zinciri), puanlı deneyim
  havuzu (1-10 skor + yeniden kullanım eşiği), tam zarf serileştirmesi.
- Curator tarzı periyodik bakım rolü ayrı iştir, buraya girmez.

## Anti-goals (teknik olarak çalışsa bile başarısız sayılır)

- Küçük sohbet sorularını delege trafiğine çevirmek (ritim katliamı).
- Sonsuz üret-düzelt döngüsü ya da "her şey harika" diyen sahte ikinci görüş.
- Onaysız release; sürüm bump'ı ile test pin'inin ayrı commit'lere bölünmesi.

## Kısıtlar

- Tek dosyalık kural değişikliği: `skills/team-protocol/SKILL.md` (+ `tests/test_skill.py`
  needle'ları, `README` tek cümle, `plugin.yaml` bump yalnız release commit'inde).
- Mevcut bölümlerle (Dağıtım kuralları, Fix Loop, Hafıza döngüsü, Kanıt disiplini,
  Fallback) çelişmeyen, onları genişleten metin.
- Eklenti genelinde Türkçe metin konvansiyonu; tanımlayıcılar İngilizce kalır.

## Yaklaşımlar (Approaches)

- **Eşik:** A geniş (her çok-adımlı iş dağılır — gecikme ritmi bozar) / **B dengeli
  (SEÇİLDİ, kullanıcı seçimi):** ARAMA/GÖREV dağılır, SOHBET kalır, BELİRSİZ sorulur /
  C dar (bugünkü hâli — hedefe ulaşmaz).
- **MetaGPT incelemesi** (delegasyon `deleg_46df9a5d`, 10 fikir, dosya yolu kanıtlı,
  3 kritik iddia elle doğrulandı): 7 fikir alındı (ön kapı, boyut merdiveni, delege
  zarfı, çıktı iskeleti, inceleme kapısı, tıkanma dedektörü, sınırlar); 3'ü faz 2'ye
  bırakıldı (abonelik etiketleri, skorlu deneyim havuzu, tam zarf). MetaGPT'nin kendi
  evrimi de sabit SOP zincirinden kural-tabanlı yönlendirmeye (`use_fixed_sop`
  bayrağının arkasına) döndüğü için uyarlama metin düzeyinde kaldı — mekanizma değil,
  kural alındı.

## Builder'a kalanlar

- Bölüm başlıkları/sırası, needle test isimleri, README cümlesi formülasyonu.
- Boyut etiketleri için örnek cümleler ve maliyet sınıfı tablosunun satırları.
- Sürüm notu formatı.

## Kapsam dosyaları

- `skills/team-protocol/SKILL.md` (+1 bölüm: "Otomatik delege (gündelik sohbet)")
- `tests/test_skill.py` (TDD needle'lar)
- `plugin.yaml` (0.3.0 → 0.4.0, release commit'inde) + `tests/test_skeleton.py` pin
- `README` (tek cümle)
