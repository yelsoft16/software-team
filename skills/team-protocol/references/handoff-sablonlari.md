# Handoff şablonları

İnceleme ONAY/RET çıktılarının ve tıkanma raporunun standart biçimleri bu
dosyadadır. Şablonlar SKILL.md'deki ONAY/RET karar sözlüğüyle ve "Fix Loop
kuralları"yla uyumludur: en fazla 2 revizyon turu, karar tek satırda ve
gerekçelidir. Rol sözleşmesi (`references/rol-sozlesmeleri.md`) farklı bir karar
sözlüğü zorunlu kılıyorsa (ör. ONAYLA / DEĞİŞİKLİK İSTE) rol sözleşmesi kazanır;
ONAY/RET yalnız varsayılan sözlüktür. agency-agents handoff-templates.md'den (MIT)
bu protokole uyarlanmıştır — alanlar bu protokolün kurallarına göre yeniden
yazılmıştır.

## 1. İnceleme ONAY şablonu

Kabul edilen inceleme çıktısı bu iskeletle yazılır:

```
Görev: [tek satır görev tanımı]
Deneme: [N]/2
Karar: ONAY

Doğrulanan maddeler:
- [kabul ölçütü / madde] — [kanıt işaretçisi: artifact yolu / test çıktısı / dosya:satır]
- [kabul ölçütü / madde] — [kanıt işaretçisi]

Slop denetimi: [yapıldı / yapılamadı] — [gerekçe; yapıldıysa sonuç]

Sonraki adım: [kime gidiyor, hangi biçimde]
```

Her doğrulanan madde tek satırdır ve sonunda kanıt işaretçisi taşır;
işaretçisiz madde doğrulanmış sayılmaz. [N], RET şablonundakiyle aynı:
düzeltme/biçim turunun numarasıdır.

## 2. İnceleme RET şablonu

Reddedilen inceleme çıktısı bu iskeletle yazılır:

```
Görev: [tek satır görev tanımı]
Deneme: [N]/2
Karar: RET

Bulgular:

1. [Başlık] — [KRİTİK|ÖNEMLİ|MİNÖR]
   Açıklama: [neyin yanlış olduğu]
   Beklenen: [ilgili kural / kabul ölçütü]
   Gerçekleşen: [gerçek durum]
   Kanıt: [dosya:satır / artifact yolu]
   Düzeltme talimatı: [somut, uygulanabilir adım]
   Değiştirilecek dosya(lar): [tam yollar]

Kabul ölçütleri durumu:
- [madde] — geçti / kaldı
- [madde] — geçti / kaldı

Slop denetimi: [yapıldı / yapılamadı] — [gerekçe; sonuç]

Revizyon talimatı:
"Yalnız listelenen bulguları düzelt; yeni özellik, refaktör veya kapsam
genişletme YAPMA. Tümü düzeltildiğinde yeniden incelemeye gönder."
"Bu [N]/2 revizyon turudur." ([N] = bu düzeltme turunun numarasıdır)
```

Her bulgu BLOK halinde yukarıdaki yedi alanın tamamıyla yazılır; alanlardan
biri boşsa bulgu tamamlanmamış sayılır. Düzeltme talimatı somut ve
uygulanabilir olmalı: "iyileştir" değil, hangi dosyada neyin değişeceği.
Revizyon talimatı şablonda zorunlu metindir, aynen yazılır.

## 3. Tıkanma / kullanıcıya karar raporu şablonu

Kullanım koşulu: 2. revizyon turunda hâlâ RET ise orkestratör bu raporu
üretip kullanıcıya sunar (SKILL.md inceleme kapısı kuralı). Döngü bu
rapordan sonra durur; karar kullanıcıdan alınmadan işe devam edilmez.

```
Görev: [tek satır görev tanımı]

Deneme geçmişi:
- 1. tur: [bulgu özeti] → [yapılan düzeltme] → [sonuç]
- 2. tur: [bulgu özeti] → [yapılan düzeltme] → [sonuç]

Kök neden analizi:
- Altta yatan neden: [kanıtla]
- Tek seferlik mi, desen mi: [tek seferlik / tekrarlayan desen]
- Görev kapsamı doğru muydu: [evet / hayır + gerekçe]

Karar seçenekleri:
- [ ] yeniden ata (farklı rol / farklı yaklaşım)
- [ ] işi böl
- [ ] yaklaşımı değiştir
- [ ] sınırlı kabul (dokümante edilmiş)
- [ ] ertele

Etki: [neyi blokluyor; zaman, kalite]

Kullanıcıya soru: [tek net karar sorusu]
```

Karar seçenekleri madde imli onay kutularıdır; kutular boş bırakılır,
işaretleme kullanıcıya aittir.

## Kullanım kılavuzu

- Kriterlerin tamamı karşılanmışsa → 1. İnceleme ONAY şablonu.
- KRİTİK/ÖNEMLİ bulgu kalmışsa → 2. İnceleme RET şablonu.
- Yalnız MİNÖR bulgu kaldıysa karar, rol sözleşmesindeki eşik kuralına göre
  verilir (ONAY'a dönebilir); minörler Sonraki adım'a yazılır.
- 2. revizyon turunda hâlâ RET ise → 3. Tıkanma / kullanıcıya karar raporu.
- Alanı eksik doldurulmuş şablon geçerli handoff sayılmaz; rapor
  tamamlanmamış sayılır ve tamamlattırılır.
