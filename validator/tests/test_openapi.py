# SPDX-License-Identifier: Apache-2.0
"""Validation tests for api-documentation/openapi-v1.yaml."""

from __future__ import annotations

import pathlib

import yaml

ROOT = pathlib.Path(__file__).resolve().parents[2]
SPEC_PATH = ROOT / "api-documentation" / "openapi-v1.yaml"


def test_openapi_spec_structure_and_examples() -> None:
    spec = yaml.safe_load(SPEC_PATH.read_text(encoding="utf-8"))
    assert spec["openapi"] == "3.1.0"
    assert spec["info"]["version"] == "1.0.0"

    paths = spec["paths"]
    for expected in ("/api/dictionary/languages", "/api/dictionary/search", "/api/dictionary/audio"):
        assert expected in paths, f"Missing path: {expected}"
        op = paths[expected]["get"]
        assert "200" in op["responses"]
        assert "429" in op["responses"]
        assert "500" in op["responses"]

    # Concrete examples on JSON 200 responses
    assert "examples" in paths["/api/dictionary/languages"]["get"]["responses"]["200"]["content"]["application/json"]
    assert "examples" in paths["/api/dictionary/search"]["get"]["responses"]["200"]["content"]["application/json"]

    # Concrete examples on error responses
    responses = spec["components"]["responses"]
    for err_name in ("BadRequest", "NotFound", "RateLimited", "ServerError"):
        assert "examples" in responses[err_name]["content"]["application/json"], f"Missing examples on {err_name}"


def test_explorer_html_references_openapi_yaml() -> None:
    html = (ROOT / "api-documentation" / "explorer.html").read_text(encoding="utf-8")
    assert "./openapi-v1.yaml" in html
    assert "SwaggerUIBundle" in html
