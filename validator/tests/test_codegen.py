# SPDX-License-Identifier: Apache-2.0
"""Tests for deterministic TypeScript and Dart model codegen."""

from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "codegen"))

import generate_models  # noqa: E402


def test_generated_models_match_schemas_zero_drift() -> None:
    artifacts = generate_models.build_artifacts()
    assert len(artifacts) == 4
    for path, expected in artifacts.items():
        assert path.exists(), f"Missing generated artifact: {path}"
        assert path.read_text(encoding="utf-8") == expected, f"Drift detected in {path}"


def test_generated_models_include_all_seven_schemas() -> None:
    ts = (ROOT / "packages" / "typescript" / "src" / "models.ts").read_text(encoding="utf-8")
    dart = (ROOT / "packages" / "dart" / "lib" / "divinari_models.dart").read_text(encoding="utf-8")
    for symbol in (
        "CurriculumUnit",
        "ExampleSentence",
        "HeritageContribution",
        "LanguageMetadata",
        "LexiconEntry",
        "ScriptureBundle",
        "WritingSystem",
    ):
        assert f"export interface {symbol}" in ts
        assert f"class {symbol}" in dart
