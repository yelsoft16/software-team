"""Content tests for the team-protocol skill: frontmatter shape + required sections.

The skill is the orchestrator's reference manual for using the injected roster.
These tests pin what the content must carry: catalogue-valid frontmatter (the
description is what the model selects on, and Hermes caps it at 60 chars) and
the core protocol concepts (orchestrator role, the team roles, delegate_task
dispatch, result verification).
"""

import pathlib

PLUGIN_DIR = pathlib.Path(__file__).resolve().parents[1]
SKILL = PLUGIN_DIR / "skills" / "team-protocol" / "SKILL.md"


def test_skill_frontmatter_and_sections():
    text = SKILL.read_text(encoding="utf-8")
    assert text.startswith("---\nname: team-protocol\n")
    assert "description:" in text[:200]
    for needle in [
        "Orkestratör",
        "explore",
        "implementer",
        "reviewer",
        "delegate_task",
        "doğrulama",
        "Hafıza döngüsü",
        "hindsight_recall",
        "hindsight_retain",
        "Öğrenimler",
        "steer",
    ]:
        assert needle in text


def test_skill_evidence_discipline_fix_loop_and_qa_row():
    text = SKILL.read_text(encoding="utf-8")
    for needle in [
        "Kanıt disiplini",
        "Önce keşif",
        "Varsayım yasağı",
        "kanıt kaynakları",
        "slop denetimi",
        "| qa |",
    ]:
        assert needle in text


def test_rol_sozlesmeleri_nine_five_block_contracts():
    """One contract per role (each role name exactly once) with the five
    mandated blocks in every contract."""
    ref = PLUGIN_DIR / "skills" / "team-protocol" / "references" / "rol-sozlesmeleri.md"
    assert ref.is_file()
    text = ref.read_text(encoding="utf-8")
    lines = text.splitlines()
    for role in [
        "explore",
        "researcher",
        "consultant",
        "planner",
        "implementer",
        "reviewer",
        "debugger",
        "writer",
        "qa",
    ]:
        assert text.count(role) == 1
        assert sum(1 for line in lines if line.strip() == f"## {role}") == 1
    for block in [
        "**Kısıtlar**",
        "**İş metodu**",
        "**Çıktı biçimi**",
        "**Başarı & başarısızlık koşulları**",
        "**NEVER-ALWAYS**",
    ]:
        assert sum(1 for line in lines if line.strip() == block) == 9


def test_rol_sozlesmeleri_researcher_confidence_label():
    """Araştırmacı raporlarında her önemli iddia güven derecesi (A/B) taşır."""
    ref = PLUGIN_DIR / "skills" / "team-protocol" / "references" / "rol-sozlesmeleri.md"
    assert ref.is_file()
    text = ref.read_text(encoding="utf-8")
    section = text.split("## researcher", 1)[1].split("\n## ", 1)[0]
    for needle in [
        "doğrudan kaynak okuması",
        "ikincil kaynak",
        "ikincil ya da daha zayıf dayanakta iddia \"çıkarım\" işaretli kalır",
        "**A**",
        "**B**",
    ]:
        assert needle in section


def test_skill_description_fits_catalogue_limit():
    text = SKILL.read_text(encoding="utf-8")
    frontmatter = text.split("---", 2)[1]
    description = next(
        line.split(":", 1)[1].strip().strip("\"'")
        for line in frontmatter.splitlines()
        if line.strip().startswith("description:")
    )
    # Non-empty: the description is the model's selection signal. ≤60 chars:
    # Hermes' catalogue limit (Task 1 review noted it).
    assert 0 < len(description) <= 60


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


def test_skill_auto_delegation_reconciliation_sentences_placement():
    """Üç uzlaştırma cümlesi tam olarak 'Otomatik delege' bölümünün içinde
    durmalı (Minor bulgu: eski needle'lar bölüm sınırı doğrulamıyordu)."""
    text = SKILL.read_text(encoding="utf-8")
    section = text.split("## Otomatik delege (gündelik sohbet)", 1)[1].split(
        "## Sonuç toplama ve doğrulama", 1
    )[0]
    for needle in [
        "Küçük GÖREV kesiti",
        "yalnız varsayılan sözlüktür",
        "iskelet yalnız üst seviye zarftır",
    ]:
        assert needle in section


def test_skill_auto_delegation_consistency_guards():
    text = SKILL.read_text(encoding="utf-8")
    # mevcut fallback ve hafıza döngüsü kuralları yerinde durmalı
    for needle in ["Küçük işleri", "Hafıza döngüsü", "Öğrenimler", "fan-out ≤4"]:
        assert needle in text


HANDOFF = PLUGIN_DIR / "skills" / "team-protocol" / "references" / "handoff-sablonlari.md"


def test_handoff_templates_verdict_shapes():
    """The handoff templates file exists and pins the mandated verdict shapes:
    ONAY/RET decision lines, the RET finding block fields, the fixed revision
    instruction, and the stall report's root-cause + decision-options blocks."""
    assert HANDOFF.is_file()
    text = HANDOFF.read_text(encoding="utf-8")
    for needle in [
        "Karar: ONAY",
        "Karar: RET",
        "rol sözleşmesi kazanır",
        "Düzeltme talimatı",
        "Değiştirilecek",
        "Yalnız listelenen",
        "Kök neden",
        "Karar seçenekleri",
    ]:
        assert needle in text


def test_skill_links_handoff_templates():
    text = SKILL.read_text(encoding="utf-8")
    section = text.split("## Fix Loop kuralları", 1)[1].split(
        "## Hafıza döngüsü", 1
    )[0]
    assert "handoff-sablonlari" in section


def test_rol_sozlesmeleri_reviewer_finding_format():
    """İnceleyen kesiti bulgu kalıbını ve damlatma yasağını taşımalı
    (needle'lar kesit içinde, tek satırda kesintisiz durur)."""
    ref = PLUGIN_DIR / "skills" / "team-protocol" / "references" / "rol-sozlesmeleri.md"
    text = ref.read_text(encoding="utf-8")
    section = text.split("## reviewer", 1)[1].split("\n## ", 1)[0]
    for needle in [
        "Başlık — Açıklama — Neden — Düzeltme — Kanıt",
        "Damlatma",
    ]:
        assert needle in section


def test_rol_sozlesmeleri_qa_evidence_rules():
    """Doğrulayıcı kesiti kanıt kurallarını taşımalı: görünüm ≠ davranış,
    kapsam boşluğu, kota yasağı."""
    ref = PLUGIN_DIR / "skills" / "team-protocol" / "references" / "rol-sozlesmeleri.md"
    text = ref.read_text(encoding="utf-8")
    section = text.split("## qa", 1)[1].split("\n## ", 1)[0]
    for needle in [
        "Görünüm ≠ davranış",
        "Kapsam boşluğu",
        "Kota yasağı",
    ]:
        assert needle in section


def test_handoff_templates_ret_carries_slop_check():
    """RET kesiti slop denetimi satırını taşımalı (ONAY'daki gibi). Doseya
    genelinde aransaydı ONAY'daki satır iğneyi tautolojik yapardı."""
    HANDOFF = PLUGIN_DIR / "skills" / "team-protocol" / "references" / "handoff-sablonlari.md"
    text = HANDOFF.read_text(encoding="utf-8")
    ret_section = text.split("## 2.", 1)[1].split("## 3.", 1)[0]
    assert "Slop denetimi" in ret_section


def test_skill_dispatch_input_gap_and_redispatch():
    """INPUT GAP protokolü ve Redispatch kuralı tam olarak 'Dağıtım kuralları'
    bölümünün içinde durmalı (iğne cümleleri tek satırda kesintisiz yazılır)."""
    text = SKILL.read_text(encoding="utf-8")
    section = text.split("## Dağıtım kuralları (dispatch)", 1)[1].split("\n## ", 1)[0]
    for needle in [
        "INPUT GAP",
        "Redispatch",
        "başarısız kalan kabul kriterini",
        "taze child",
    ]:
        assert needle in section


def test_rol_sozlesmeleri_implementer_verification_independence():
    """Uygulayıcı kesiti doğrulama bağımsızlığı kuralını taşımalı
    (iğne cümleleri tek satırda kesintisiz yazılır)."""
    ref = PLUGIN_DIR / "skills" / "team-protocol" / "references" / "rol-sozlesmeleri.md"
    text = ref.read_text(encoding="utf-8")
    section = text.split("## implementer", 1)[1].split("\n## ", 1)[0]
    for needle in [
        "spec uygulamaya değil",
        "ayrı iş olarak açılır",
    ]:
        assert needle in section


def test_skill_single_source_rule():
    """Tek kaynak kuralı tam olarak uzlaştırma kuralları listesinin içinde
    durmalı (iğne dizesi tek satırda kesintisiz yazılır)."""
    text = SKILL.read_text(encoding="utf-8")
    section = text.split("## Otomatik delege (gündelik sohbet)", 1)[1].split(
        "## Sonuç toplama ve doğrulama", 1
    )[0]
    assert "Kural tek kaynakta yaşar" in section


def test_rol_sozlesmeleri_consultant_thesis_review():
    """Büyük karar öncesi tez-inceleme dörtlüsü zorunlu; dört kalıp TEK
    fiziksel satırda kesintisiz geçmeli (satır sarması bölemez)."""
    ref = PLUGIN_DIR / "skills" / "team-protocol" / "references" / "rol-sozlesmeleri.md"
    assert ref.is_file()
    text = ref.read_text(encoding="utf-8")
    section = text.split("## consultant", 1)[1].split("\n## ", 1)[0]
    needles = [
        "Karşı-sav",
        "Pre-mortem",
        "Konsensüs farkı",
        "Tezi bozan riskler",
    ]
    for needle in needles:
        assert needle in section
    assert any(all(n in line for n in needles) for line in section.splitlines())


def test_skill_dispatch_option_envelope():
    """option" zarf kuralı tam olarak 'Dağıtım kuralları' bölümünün içinde
    durmalı (iğne cümleleri tek satırda kesintisiz yazılır)."""
    text = SKILL.read_text(encoding="utf-8")
    section = text.split("## Dağıtım kuralları (dispatch)", 1)[1].split("\n## ", 1)[0]
    for needle in [
        "tasks=[{goal, context, option",
        "rota gerçekten uygulandı mı",
    ]:
        assert needle in section
