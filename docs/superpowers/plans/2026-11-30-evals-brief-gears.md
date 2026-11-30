# Plan: Evals katmanı + brief dişlileri (v0.6.0)

Tarih: 2026-11-30 · Dal: `feature/evals-brief-gears` · Yöntem: subagent-driven
(implementer + taze reviewer; RED→GREEN TDD)

Kaynak: `Shubhamsaboo/awesome-llm-apps` (Apache-2.0) `agent_skills/` — yalnızca
`evals/` doğrulama katmanı (tetik + davranış) ve `advisor-orchestrator-worker`
worker-brief kalıbından iki mekanik uyarlandı; uygulama örnekleri ve diğer
skill'ler bilinçli alınmadı.

## Görev A — Evals katmanı (P1)

- `evals/README.md`: 2-katmanlı uyarlanmış doğrulama (tetik + davranış),
  koşum (`python3 -m pytest tests/test_evals.py -q`), upstream atfı
- `evals/team-protocol/trigger-cases.json`: `trigger_signature` + pozitif
  (GÖREV/ARAMA) + near-miss negatif (SOHBET/BELİRSİZ) vakalar; değişmez:
  her pozitif ≥1 imza kelimesi taşır, hiçbir negatif taşımaz
- `evals/team-protocol/evals.json`: davranışsal senaryolar (`expectations[]`)
- `evals/memory-maintenance/trigger-cases.json`: tetik ("bakım yapalım") +
  negatifler ("bunu hafızana yaz" vb.)
- `tests/test_evals.py`: deterministik — şema + imza ayrımı + tekil id +
  beklenti doluluğu + skill başına vaka tabanları (RED→GREEN)
- Türkçe İ/ı casefold tuzağına karşı eşleşme `casefold()` + birleşik-nokta
  normalizasyonu ile yapılır

## Görev B — Brief dişlileri (P2)

`skills/team-protocol/SKILL.md` Dağıtım kuralları'na iki madde:

- **INPUT GAP protokolü:** eksik/çelişkili girdi varsa child uydurmaz — raporun
  başına `INPUT GAP` + tek satır yazar, elindekiyle devam eder; orkestratör
  girdiyi tamamlayıp taze child ile yeniden dağıtır
- **Redispatch kuralı:** her dağıtım tazedir; revizyon/FIX dönüşünde yeni brief
  başarısız kalan kabul kriterini isimleyerek ve girdileri yeniden tam vererek
  yazılır

- `tests/test_skill.py`: bölüm-kapsamlı needle'lar (RED→GREEN)

## Görev C — Release (orkestratörde)

- Birleşik son inceleme (Görev B spec + fix reçeteleri + bütün-dal tutarlılığı)
  → fix turu 1 (ön kapı etiket sözlüğü + test birleştirme) → Deneme 2/2 ONAY
- Release commit'i (tek commit): `plugin.yaml` 0.6.0 + `tests/test_skeleton.py`
  pin `== "0.6.0"` + README'ye tek cümle + bu plan dokümanı
- Tam suite o commit state'inde yeşil → tag `v0.6.0` → push

## Kabul ölçütleri

- Her görev: RED izlenmiş, testler GREEN, tam suite yeşil, commit SHA raporlu
- Trigger imza değişmezi testle bağlanmış; mevcut testler zayıflatılmamış
- Reviewer ONAY'ı; fix döngüsü en fazla 2 revizyon
