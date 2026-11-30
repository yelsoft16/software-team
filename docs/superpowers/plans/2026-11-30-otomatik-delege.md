# Otomatik Delege (gündelik sohbet) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** team-protocol skill'ine "Otomatik delege (gündelik sohbet)" bölümünü ekleyerek gündelik sohbette işlerin otomatik dağıtılmasını sağlamak (v0.4.0).

**Architecture:** Tek metin katmanı — SKILL.md'ye mevcut dispatch kurallarının yanına 7 bloklu yeni bölüm; davranış iğneleni tests/test_skill.py literal needle'larıyla sabitlenir. Kod/hook yok.

**Tech Stack:** Markdown (SKILL.md), pytest (needle testleri), git (tek release commit kuralı).

**Spec:** `docs/superpowers/specs/2026-11-30-otomatik-delege-design.md` (kullanıcı onaylı)

## Global Constraints

- Metin **Türkçe**; tanımlayıcılar/terimler (SOHBET, ONAY/RET vb.) olduğu gibi kalır.
- Mevcut SKILL.md bölümlerine **dokunma** — yalnızca ekleme; "Küçük işleri… delege etme" fallback kuralı korunur.
- Needle'lar **literal substring**'dir (regex/gevşek eşleşme yok); plan metnindeki token'lar birebir yazılır.
- Yeni bölüm `## Sonuç toplama ve doğrulama` başlığından **hemen önce** yerleşir.
- Release kuralı (kullanıcı, değişmez): `plugin.yaml` sürüm bump'ı VE `tests/test_skeleton.py` pin güncellemesi **AYNI release commit'inde** → o state'te tam test suite → **sonra** tag.
- Branch: `feature/auto-delegation`; her task kendi commit'i.

## Review Focus

1. Yeni SOHBET kuralı mevcut "Küçük işleri delege etme" fallback kuralıyla çelişmemeli → Task 2 guard needle'ı (`"Küçük işleri"`) bu iki kuralın birlikte durmasını iğneler.
2. Needle'lar kozmetik metin değişikliğinde kırılmamalı → yalnız terim token'ları needle'lanır (cümle değil) — Task 1/2 test adımlarında böyle verildi.
3. Sürüm tutarlılığı: manifest `version` == `test_skeleton` pin'i → Task 3'te aynı commit + tam suite.
4. Boyut merdiveni ↔ `fan-out ≤4` ↔ config `max_concurrent_children: 4` tutarlılığı → Task 2 needle'ı `fan-out ≤4` + metinde config'e referans cümlesi.
5. Çıktı iskeleti mevcut "Öğrenimler zorunlu" rapor sözleşmesiyle çelişmemeli (iskelet Öğrenimler'i korur, yok etmez) → Task 2 needle listesi `Öğrenimler` + `Açık Sorular`'ı birlikte iğneler.

---

### Task 1: Ön kapı + boyut merdiveni + delege zarfı kuralları

**Files:**
- Modify: `skills/team-protocol/SKILL.md` (yeni bölüm: `## Sonuç toplama ve doğrulama` başlığından hemen önce)
- Test: `tests/test_skill.py` (yeni test fonksiyonu)

**Interfaces:**
- Consumes: mevcut `SKILL` pathlib fixture'ı (`tests/test_skill.py:13-14`).
- Produces: SKILL.md'de `## Otomatik delege (gündelik sohbet)` başlığı — Task 2 bu başlığın ALTINA ikinci test grubunu yazar.

- [ ] **Step 1: Write the failing test**

```python
def test_skill_auto_delegation_gate_sizing_envelope():
    text = SKILL.read_text(encoding="utf-8")
    for needle in [
        "## Otomatik delege (gündelik sohbet)",
        "SOHBET",
        "ARAMA",
        "GÖREV",
        "BELİRSİZ",
        "netleştirme sorusu",
        "S/M/L/XL",
        "alıcı",
        "iş tipi",
        "kabul kriteri",
    ]:
        assert needle in text
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/test_skill.py::test_skill_auto_delegation_gate_sizing_envelope -v`
Expected: FAIL (`## Otomatik delege (gündelik sohbet)` not found)

- [ ] **Step 3: SKILL.md'ye bölümü yaz**

`## Sonuç toplama ve doğrulama` başlığından hemen önce, üç alt blok:

1. **Ön kapı:** Her kullanıcı mesajı önce 4 etiketten birine düşer — **SOHBET** (tek adımlık hızlı cevap: doğrudan yanıt, delege yok) · **ARAMA** (tek çocuk: researcher/explore) · **GÖREV** (delege + boyut merdiveni) · **BELİRSİZ** (delege yok; tek **netleştirme sorusu** — varsayım yasağının operasyonel karşılığı). Sınıflandırma yalnız yeni kullanıcı mesajında yapılır; "sohbet" denilen cevapta delege izi varsa etiket GÖREV'e düzeltilir.
2. **Boyut merdiveni:** İlk mesajda iş **S/M/L/XL** etiketlenir ve duyuruda görünür — S = tek çocuk tek tur; M = +ikinci görüş (consultant/reviewer); L = keşif→üretim→inceleme zinciri; XL = L + paralel fan-out (**fan-out ≤4**, config `max_concurrent_children` ile aynı). S işe XL zincir yasak; büyütme serbest, küçültme gerekçeli.
3. **Delege zarfı:** Her dağıtım şu dört alanı taşır: **alıcı** (tek rol; fan-out ise satır satır) · **iş tipi** · **beklenen çıktı şablonu** · **kabul kriteri**. Alıcısı veya çıktısı yazılmayan dağıtım yapılmaz.

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/test_skill.py::test_skill_auto_delegation_gate_sizing_envelope -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git checkout -b feature/auto-delegation
git add skills/team-protocol/SKILL.md tests/test_skill.py
git commit -m "feat: auto-delegation gate, sizing ladder and dispatch envelope"
```

---

### Task 2: Çıktı iskeleti + inceleme kapısı + tıkanma + sınırlar

**Files:**
- Modify: `skills/team-protocol/SKILL.md` (Task 1'in bölümünün içine / devamına)
- Test: `tests/test_skill.py` (yeni test fonksiyonu)

**Interfaces:**
- Consumes: Task 1'in `## Otomatik delege (gündelik sohbet)` başlığı ve üç bloğu.
- Produces: Bölümün tam 7 bloklu hâli; Task 3 yalnız sürüm/README'e dokunur.

- [ ] **Step 1: Write the failing test**

```python
def test_skill_auto_delegation_report_review_stall_limits():
    text = SKILL.read_text(encoding="utf-8")
    for needle in [
        "Özet",
        "Bulgular",
        "Açık Sorular",
        "Sonraki adım",
        "ONAY/RET",
        "self-review yasak",
        "2 revizyon",
        "farklı yaklaş",
        "durdurulur",
        "maliyet sınıfı",
        "hafif/orta/ağır",
    ]:
        assert needle in text


def test_skill_auto_delegation_consistency_guards():
    text = SKILL.read_text(encoding="utf-8")
    # mevcut fallback ve hafıza döngüsü kuralları yerinde durmalı
    for needle in ["Küçük işleri", "Hafıza döngüsü", "Öğrenimler", "fan-out ≤4"]:
        assert needle in text
```

- [ ] **Step 2: Run tests to verify they fail**

Run: `pytest tests/test_skill.py::test_skill_auto_delegation_report_review_stall_limits tests/test_skill.py::test_skill_auto_delegation_consistency_guards -v`
Expected: FAIL (yeni needle'lar yok; `fan-out ≤4` Task 1'de yazıldıysa ikinci testteki diğer needle'lar yine FAIL)

- [ ] **Step 3: SKILL.md'ye dört bloğu daha yaz**

4. **Çıktı iskeleti:** Her çocuk raporu sabit iskelet taşır — **Özet** (≤5 satır) · **Bulgular** (her madde kanıt yoluyla: dosya:satır / URL / komut çıktısı) · **Öğrenimler** (mevcut sözleşme korunur) · **Açık Sorular** (cevaplanmadan ilerlenmez) · **Sonraki adım**.
5. **İnceleme kapısı:** İkinci görüş/inceleme çıktısı = numaralı bulgular (her biri neden + nasıl düzeltilir) + tek satır karar: **ONAY/RET**. İnceleyen rol üreticiden farklı olmalı (**self-review yasak**). RET ise en fazla **2 revizyon** turu; 2. turda hâlâ RET ise döngü durur, çözülemeyen maddeler kullanıcıya raporlanır. "Bulgu yok" diyen inceleme, kriter listesinin her maddesine tek tek cevap vermeden kabul edilmez.
6. **Tıkanma dedektörü:** Çocuk aynı bulguyu/komutu 2. kez tekrarlarsa orkestratör **farklı yaklaş** ister (aynı çıktı yasak); 3. tekrarda çocuk **durdurulur** ve kullanıcıya tek satır tıkanma bildirimi gider. Raporda "yeni kanıt yok" varsa rapor tamamlanmış sayılmaz.
7. **Sınırlar:** fan-out ≤4 (config `max_concurrent_children`), çocuk çocuk açmaz (`max_spawn_depth: 1`), her dağıtımda **maliyet sınıfı** etiketi: **hafif/orta/ağır** (hafif = 1 arama; orta = dosya taraması; ağır = tam rapor). Sınıf aşılırsa çocuk durur ve gerekçe ister.

- [ ] **Step 4: Run tests to verify they pass**

Run: `pytest tests/test_skill.py -v`
Expected: PASS (tüm test_skill testleri yeşil)

- [ ] **Step 5: Commit**

```bash
git add skills/team-protocol/SKILL.md tests/test_skill.py
git commit -m "feat: report skeleton, review gate, stall detector and hard limits"
```

---

### Task 3: README + release v0.4.0 (bump + pin tek commit, suite, tag)

**Files:**
- Modify: `README.md`
- Modify: `.hermes-plugin/plugin.yaml` (`version: 0.3.0` → `version: 0.4.0`)
- Modify: `tests/test_skeleton.py:24` (pin `== "0.3.0"` → `== "0.4.0"`)

**Interfaces:**
- Consumes: Task 1+2'nin tamamlanmış SKILL.md'si (metin bu task'ta değişmez).
- Produces: tag `v0.4.0` (remote), kullanıcılar `hermes plugins update software-team` ile günceller.

- [ ] **Step 1: Pin testini güncelle (RED)**

`tests/test_skeleton.py:24`: `assert m["version"] == "0.4.0"`

Run: `pytest tests/test_skeleton.py::test_manifest_declares_hook_and_version -v`
Expected: FAIL (manifest hâlâ 0.3.0)

- [ ] **Step 2: Manifest bump (GREEN)**

`.hermes-plugin/plugin.yaml`: `version: 0.4.0`

Run: `pytest tests/test_skeleton.py::test_manifest_declares_hook_and_version -v`
Expected: PASS

- [ ] **Step 3: README cümlesi**

README'de yetenek listesine tek cümle: "Gündelik sohbette otomatik delege: ön kapı sınıflandırması, S/M/L/XL boyut merdiveni ve kanıt raporu iskeletiyle işler otomatik dağılır."

- [ ] **Step 4: Tam suite o state'te**

Run: `pytest -q`
Expected: tüm testler PASS (mevcut 100 + 3 yeni = 103 civarı; sayı önemli değil, HEPSI yeşil)

- [ ] **Step 5: TEK release commit (bump + pin birlikte)**

```bash
git add .hermes-plugin/plugin.yaml tests/test_skeleton.py README.md
git commit -m "release: v0.4.0 — otomatik delege (gündelik sohbet)"
```

- [ ] **Step 6: Tag + push**

```bash
git tag v0.4.0
git push origin feature/auto-delegation
# PR/merge akışı: main'e merge edildikten sonra:
git push origin main v0.4.0
```

Merge öncesi son bütün-dal incelemesi (reviewer) şarttır; tag yalnız yeşil suite üzerinde.
