# SPDX-License-Identifier: Apache-2.0
"""Automated tests for the Divinari contributor scaffold CLI."""

import pathlib
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "validator"))

import divinari_scaffold  # noqa: E402
import divinari_validate  # noqa: E402


def test_generated_scaffold_passes_all_validators(tmp_path: pathlib.Path) -> None:
    out_dir = tmp_path / "ceb-pack"
    created = divinari_scaffold.generate_scaffold(
        code="ceb",
        name="Cebuano",
        native_name="Sinugboanon",
        family="Austronesian",
        region="Central Visayas, Philippines",
        script="Latin",
        output_dir=out_dir,
        contributor="Test Contributor",
    )
    assert len(created) == 5

    checks = [
        ("metadata.json", "schemas/language-metadata.schema.json"),
        ("lexicon.json", "schemas/lexicon-entry.schema.json"),
        ("examples.json", "schemas/example-sentence.schema.json"),
        ("heritage.json", "schemas/heritage-contribution.schema.json"),
    ]
    for filename, schema_rel in checks:
        errs = divinari_validate.validate_file(out_dir / filename, ROOT / schema_rel)
        assert errs == [], f"{filename} failed validation: {errs}"


def test_generated_scaffold_rejects_invalid_code(tmp_path: pathlib.Path) -> None:
    with pytest.raises(ValueError):
        divinari_scaffold.generate_scaffold(
            code="INVALID_CODE!",
            name="Bad",
            native_name="Bad",
            family="Test",
            region="Test",
            script="Latin",
            output_dir=tmp_path / "bad",
        )
