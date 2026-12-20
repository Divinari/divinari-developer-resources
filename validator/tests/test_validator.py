# SPDX-License-Identifier: Apache-2.0
"""Automated tests for Divinari clean-room schemas and validator CLI."""

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "validator"))

import divinari_validate  # noqa: E402

SCHEMA_PAIRS = [
    ("schemas/language-metadata.schema.json", "examples/valid-language-metadata-tl.json"),
    ("schemas/lexicon-entry.schema.json", "examples/valid-lexicon-tl.json"),
    ("schemas/example-sentence.schema.json", "examples/valid-example-sentence-tl.json"),
    ("schemas/writing-system.schema.json", "examples/valid-writing-system-baybayin.json"),
    ("schemas/curriculum-unit.schema.json", "examples/valid-curriculum-unit.json"),
    ("schemas/heritage-contribution.schema.json", "examples/valid-heritage-contribution.json"),
    ("schemas/scripture-bundle.schema.json", "examples/valid-scripture-kjv-excerpt.json"),
]


def test_all_valid_examples_pass() -> None:
    for schema_rel, example_rel in SCHEMA_PAIRS:
        errs = divinari_validate.validate_file(ROOT / example_rel, ROOT / schema_rel)
        assert errs == [], f"{example_rel} unexpectedly failed: {errs}"


def test_invalid_numbered_placeholder_rejected() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-numbered-placeholder.json",
        ROOT / "schemas/lexicon-entry.schema.json",
    )
    assert any("synthetic numeric suffix" in e or "commercial trade instrument" in e for e in errs), errs


def test_invalid_bad_license_rejected() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-bad-license.json",
        ROOT / "schemas/lexicon-entry.schema.json",
    )
    assert any("license" in e.lower() for e in errs), errs


def test_invalid_duplicate_concept_rejected() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-duplicate-key.json",
        ROOT / "schemas/lexicon-entry.schema.json",
    )
    assert any("duplicate" in e.lower() for e in errs), errs


def test_invalid_token_span_rejected() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-bad-token-span.json",
        ROOT / "schemas/example-sentence.schema.json",
    )
    assert any("surface" in e.lower() or "slice" in e.lower() for e in errs), errs


def test_invalid_nfd_unicode_has_line_col_codepoints() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-nfd-unicode.json",
        ROOT / "schemas/lexicon-entry.schema.json",
    )
    assert any("NFC" in e and "line " in e and "col " in e and "U+0065 U+0301" in e for e in errs), errs


def test_invalid_crlf_reports_count_and_offset() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-crlf.json",
        ROOT / "schemas/lexicon-entry.schema.json",
    )
    assert any("CRLF" in e and "byte offset" in e for e in errs), errs


def test_invalid_bom_reports_offset() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-bom.json",
        ROOT / "schemas/lexicon-entry.schema.json",
    )
    assert any("UTF-8 BOM" in e and "byte offset 0" in e for e in errs), errs


def test_invalid_missing_newline_rejected() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-missing-newline.json",
        ROOT / "schemas/lexicon-entry.schema.json",
    )
    assert any("missing trailing newline" in e for e in errs), errs


def test_invalid_synthetic_nuance_rejected() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-synthetic-nuance.json",
        ROOT / "schemas/lexicon-entry.schema.json",
    )
    assert any("nuance" in e.lower() for e in errs), errs


def test_invalid_forbidden_citation_rejected() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-forbidden-citation.json",
        ROOT / "schemas/lexicon-entry.schema.json",
    )
    assert any("edge-tts" in e.lower() for e in errs), errs


def test_invalid_stroke_oob_rejected() -> None:
    errs = divinari_validate.validate_file(
        ROOT / "examples/invalid-fixtures/invalid-stroke-oob.json",
        ROOT / "schemas/writing-system.schema.json",
    )
    assert any("out of bounds" in e or "maximum" in e or "greater than the maximum" in e for e in errs), errs


def test_cli_json_output_flag(capsys, monkeypatch) -> None:
    import json

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "divinari_validate.py",
            "--json",
            "--schema",
            str(ROOT / "schemas/lexicon-entry.schema.json"),
            str(ROOT / "examples/valid-lexicon-tl.json"),
        ],
    )
    code = divinari_validate.main()
    assert code == 0
    out = json.loads(capsys.readouterr().out)
    assert out["valid"] is True
    assert out["error_count"] == 0


def test_all_schemas_declare_v1_canonical_id() -> None:
    import json

    for p in sorted((ROOT / "schemas").glob("*.schema.json")):
        data = json.loads(p.read_text(encoding="utf-8"))
        assert data["$schema"] == "https://json-schema.org/draft/2020-12/schema"
        assert data["$id"] == f"https://divinari.app/schemas/v1/{p.name}"
        assert data["properties"]["schema_version"] == {"type": "string", "const": "1.0.0"}
