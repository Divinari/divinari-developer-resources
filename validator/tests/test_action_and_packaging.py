# SPDX-License-Identifier: Apache-2.0
"""Tests for action.yml reusable GitHub Action and pyproject.toml packaging."""

from __future__ import annotations

import pathlib
import tomllib

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]


def test_action_yml_valid_composite_action() -> None:
    action = yaml.safe_load((ROOT / "action.yml").read_text(encoding="utf-8"))
    assert action["name"] == "Divinari Validate Action"
    assert action["runs"]["using"] == "composite"
    inputs = action["inputs"]
    assert inputs["schema"]["required"] is True
    assert inputs["files"]["required"] is True
    assert "json" in inputs
    assert "python-version" in inputs


def test_pyproject_toml_defines_console_scripts() -> None:
    data = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    project = data["project"]
    assert project["name"] == "divinari-validator"
    assert project["version"] == "1.0.0"
    scripts = project["scripts"]
    assert scripts["divinari-validate"] == "divinari_validate:main"
    assert scripts["divinari-scaffold"] == "divinari_scaffold:main"
