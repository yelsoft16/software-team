"""Deterministic tests for the evals layer: trigger/routing case sets and
behavioral expectation sets for the team skills.

Two layers live under evals/: trigger-cases.json (front-door classification
cases held honest by a signature-word invariant) and evals.json (behavioral
expectations[] — token-spending human/LLM review material; only its schema is
verified here). Matching runs through _norm(): the Turkish dotted capital I
lowercases to "i" + combining dot above and must fold onto plain "i", or
signature matching silently misses.
"""

import json
import pathlib

PLUGIN_DIR = pathlib.Path(__file__).resolve().parents[1]
EVALS_DIR = PLUGIN_DIR / "evals"
SKILLS = ["team-protocol", "memory-maintenance"]

# Spec tabanları: skill başına asgari vaka adetleri (toplam/pozitif/negatif).
CASE_FLOORS = {
    "team-protocol": {"total": 8, "positive": 5, "negative": 3},
    "memory-maintenance": {"positive": 3, "negative": 3},
}


def _norm(text):
    return text.casefold().replace("i\u0307", "i")


def _hits(prompt, signature):
    p = _norm(prompt)
    return [w for w in signature if _norm(w) in p]


def _load_trigger_cases(skill):
    path = EVALS_DIR / skill / "trigger-cases.json"
    assert path.is_file(), f"eksik eval dosyası: {path}"
    return json.loads(path.read_text(encoding="utf-8"))


def test_trigger_cases_schema():
    for skill in SKILLS:
        data = _load_trigger_cases(skill)
        assert data["skill"] == skill
        assert data["purpose"].strip()
        signature = data["trigger_signature"]
        assert isinstance(signature, list) and signature
        assert all(isinstance(w, str) and w.strip() for w in signature)
        cases = data["cases"]
        floors = CASE_FLOORS[skill]
        assert len(cases) >= floors.get("total", 0), (
            f"{skill}: toplam vaka {floors.get('total')} tabanının altında"
        )
        ids = [c["id"] for c in cases]
        assert len(ids) == len(set(ids))
        positives = negatives = 0
        for c in cases:
            for key in ("id", "prompt", "should_trigger", "assert"):
                assert key in c, f"{skill}: vakada {key} eksik"
            assert isinstance(c["should_trigger"], bool)
            assert str(c["id"]).strip()
            assert c["prompt"].strip()
            assert c["assert"].strip()
            if c["should_trigger"]:
                positives += 1
            else:
                negatives += 1
        assert positives >= floors["positive"], (
            f"{skill}: pozitif vaka {floors['positive']} tabanının altında"
        )
        assert negatives >= floors["negative"], (
            f"{skill}: negatif vaka {floors['negative']} tabanının altında"
        )


def test_trigger_signature_separates_cases():
    # Turkish dotted capital I must fold onto plain i, not "i" + combining dot.
    assert _norm("İnceleme") == _norm("inceleme")
    assert _hits("İnceleme gerekli", ["inceleme"])
    for skill in SKILLS:
        data = _load_trigger_cases(skill)
        signature = data["trigger_signature"]
        for c in data["cases"]:
            hits = _hits(c["prompt"], signature)
            if c["should_trigger"]:
                assert hits, (
                    f"{skill}/{c['id']}: tetik vakası imza kelimesi taşımıyor — "
                    f"{c['prompt']!r}"
                )
            else:
                assert not hits, (
                    f"{skill}/{c['id']}: negatif vaka imza kelimesi taşıyor — "
                    f"{hits} / {c['prompt']!r}"
                )


def test_evals_json_shape():
    path = EVALS_DIR / "team-protocol" / "evals.json"
    assert path.is_file(), f"eksik eval dosyası: {path}"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["skill_name"] == "team-protocol"
    evals = data["evals"]
    assert len(evals) >= 2
    ids = [e["id"] for e in evals]
    assert len(ids) == len(set(ids))
    for e in evals:
        assert e["prompt"].strip()
        assert e["expected_output"].strip()
        expectations = e["expectations"]
        assert isinstance(expectations, list) and len(expectations) >= 3
        assert all(x.strip() for x in expectations)


def test_eval_files_exist_for_both_skills():
    for skill in SKILLS:
        assert (EVALS_DIR / skill / "trigger-cases.json").is_file()
