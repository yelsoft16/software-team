# Evals: skill tetik ve davranış doğrulaması

Bu katman, skill'lerin TETİK eşiklerini ve DAVRANIŞ beklentilerini makinece
doğrular. Kuruluma dahil değildir; yalnız doğrulama amaçlıdır ve çalışma
zamanına kod eklemez.

İki katman vardır:

1. **Tetik & routing** (her skill altında `trigger-cases.json`): pozitif +
   near-miss negatif vakalar, imza kelime ayrımıyla; ön kapı sınıflandırmasının
   (SOHBET/ARAMA/GÖREV/BELİRSİZ) hangi mesajları takım iş akışına yönlendirdiği
   vakalarla sabitlenir. İmza eşleşmesi gövde-alt-dizesiyle yapılır (Türkçe ekli
   çekimler dahil); negatif vakalar imza gövdesinin hiçbir çekimini barındıramaz.
2. **Davranışsal** (her skill altında `evals.json`): `expectations[]` listeleri;
   bu katman token harcar, isteğe bağlı insan/LLM denetimi içindir — bizde
   yalnız şeması test edilir.

## Koşum

    python3 -m pytest tests/test_evals.py -q

## Atıf

Upstream Shubhamsaboo/awesome-llm-apps `agent_skills/evals/` (Apache-2.0)
iskeletinden uyarlanmıştır.
