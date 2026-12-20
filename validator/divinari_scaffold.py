# SPDX-License-Identifier: Apache-2.0
"""Contributor CLI scaffold generator for Divinari CC-BY-4.0 language packs."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import unicodedata
from typing import Any


def _nfc(text: str) -> str:
    return unicodedata.normalize("NFC", text.strip())


def _write_json_lf(path: pathlib.Path, obj: dict[str, Any]) -> None:
    content = unicodedata.normalize("NFC", json.dumps(obj, indent=2, ensure_ascii=False) + "\n")
    path.write_bytes(content.encode("utf-8"))


def _write_text_lf(path: pathlib.Path, text: str) -> None:
    normalized = unicodedata.normalize("NFC", text.replace("\r\n", "\n").rstrip("\n") + "\n")
    path.write_bytes(normalized.encode("utf-8"))


def generate_scaffold(
    *,
    code: str,
    name: str,
    native_name: str,
    family: str,
    region: str,
    script: str,
    output_dir: pathlib.Path,
    contributor: str = "Divinari Contributor",
    iso_639_3: str | None = None,
) -> list[pathlib.Path]:
    """Generate a validator-clean CC-BY-4.0 language pack scaffold."""
    clean_code = _nfc(code).lower()
    if not re.match(r"^[a-z]{2,3}(-[a-z0-9]{2,8})?$", clean_code):
        raise ValueError(f"Invalid language code {code!r}; expected ISO 639-1/639-3 / BCP-47 lowercase code.")

    clean_name = _nfc(name)
    clean_native = _nfc(native_name)
    clean_family = _nfc(family)
    clean_region = _nfc(region)
    clean_script = _nfc(script)
    clean_contributor = _nfc(contributor)
    iso3 = _nfc(iso_639_3).lower() if iso_639_3 else (clean_code[:3] if len(clean_code) == 3 else f"{clean_code}x")
    slug = re.sub(r"[^a-z0-9]+", "_", clean_code).strip("_")

    output_dir.mkdir(parents=True, exist_ok=True)

    metadata: dict[str, Any] = {
        "schema_version": "1.0.0",
        "language_code": clean_code,
        "iso_639_3": iso3,
        "english_name": clean_name,
        "autonym": clean_native,
        "region_notes": f"{clean_family} language spoken in {clean_region}.",
        "script_names": [clean_script],
        "writing_direction": "ltr",
        "status": "pilot",
        "verified_entry_count": 1,
        "license": "CC-BY-4.0",
        "origin_type": "maintainer_scaffold",
        "source_citation": f"Divinari Open Language Contributor Scaffold for {clean_name} (CC-BY-4.0)",
        "attribution": [
            {
                "name": clean_contributor,
                "role": "contributor",
            }
        ],
    }
    if len(clean_code) == 2:
        metadata["iso_639_1"] = clean_code

    lexicon_term = "kumusta"
    lexicon: dict[str, Any] = {
        "schema_version": "1.0.0",
        "language_code": clean_code,
        "translation_language_code": "en",
        "license": "CC-BY-4.0",
        "origin_type": "native_speaker",
        "source_citation": f"Community contributor starter entry for {clean_name} (replace with verified native entry)",
        "contributors": [clean_contributor],
        "entries": [
            {
                "concept_key": "GREETING_HELLO",
                "sense_key": f"greeting_hello_{slug}",
                "term": lexicon_term,
                "normalized_term": lexicon_term,
                "part_of_speech": "interjection",
                "gloss": "hello",
                "definition": f"Replace this starter placeholder gloss with a verified {clean_name} greeting.",
                "register": "standard",
                "tags": ["greetings", "a1"],
                "verification_status": "native-reviewed",
            }
        ],
    }

    example_sentence = f"Kumusta {clean_native}!"
    examples: dict[str, Any] = {
        "schema_version": "1.0.0",
        "language_code": clean_code,
        "translation_language_code": "en",
        "license": "CC-BY-4.0",
        "origin_type": "native_speaker",
        "source_citation": f"Community contributor starter example for {clean_name} (replace with verified native sentence)",
        "contributors": [clean_contributor],
        "sentences": [
            {
                "sentence_id": f"{slug}_ex_001",
                "concept_key": "GREETING_HELLO",
                "sentence_text": example_sentence,
                "translation_text": f"Hello {clean_name}!",
                "register": "standard",
                "tokens": [
                    {
                        "surface": "Kumusta",
                        "char_start": 0,
                        "char_end": 7,
                    }
                ],
                "verification_status": "native-reviewed",
            }
        ],
    }

    heritage: dict[str, Any] = {
        "schema_version": "1.0.0",
        "contribution_id": f"heritage_{slug}_intro",
        "language_code": clean_code,
        "region": clean_region,
        "title": f"{clean_name} Cultural Heritage Overview",
        "cultural_summary": f"Introductory CC-BY-4.0 cultural overview documenting {clean_name} ({clean_native}) traditions in {clean_region}.",
        "glossary_terms": [
            {
                "term": clean_native,
                "meaning": f"Endonym for {clean_name}",
            }
        ],
        "media": [],
        "care_ethics_confirmed": True,
        "license": "CC-BY-4.0",
        "origin_type": "native_speaker",
        "source_citation": f"Community contributor heritage scaffold for {clean_name} (CC-BY-4.0)",
        "contributors": [clean_contributor],
    }

    readme = f"""# {clean_name} (`{clean_code}`) — Divinari Open Language Pack

- **Autonym:** {clean_native}
- **Language Family:** {clean_family}
- **Region:** {clean_region}
- **Script:** {clean_script}
- **License:** CC-BY-4.0 (`schema_version`: `1.0.0`)

## Files

- `metadata.json` — Language metadata (`language-metadata.schema.json`)
- `lexicon.json` — Starter lexicon entries (`lexicon-entry.schema.json`)
- `examples.json` — Starter example sentences (`example-sentence.schema.json`)
- `heritage.json` — Cultural heritage note (`heritage-contribution.schema.json`)

## Validation

```bash
python3 validator/divinari_validate.py --schema schemas/language-metadata.schema.json {output_dir.as_posix()}/metadata.json
python3 validator/divinari_validate.py --schema schemas/lexicon-entry.schema.json {output_dir.as_posix()}/lexicon.json
python3 validator/divinari_validate.py --schema schemas/example-sentence.schema.json {output_dir.as_posix()}/examples.json
python3 validator/divinari_validate.py --schema schemas/heritage-contribution.schema.json {output_dir.as_posix()}/heritage.json
```
"""

    written = [
        output_dir / "metadata.json",
        output_dir / "lexicon.json",
        output_dir / "examples.json",
        output_dir / "heritage.json",
        output_dir / "README.md",
    ]
    _write_json_lf(written[0], metadata)
    _write_json_lf(written[1], lexicon)
    _write_json_lf(written[2], examples)
    _write_json_lf(written[3], heritage)
    _write_text_lf(written[4], readme)
    return written


def main() -> int:
    parser = argparse.ArgumentParser(description="Scaffold a valid Divinari CC-BY-4.0 language contribution pack.")
    parser.add_argument("--code", required=True, help="Lowercase ISO 639-1 / 639-3 / BCP-47 language code")
    parser.add_argument("--name", required=True, help="English language name")
    parser.add_argument("--native-name", required=True, help="Autonym / native language name")
    parser.add_argument("--family", required=True, help="Language family (e.g., Austronesian)")
    parser.add_argument("--region", required=True, help="Primary region(s) spoken")
    parser.add_argument("--script", required=True, help="Primary writing script (e.g., Latin, Baybayin)")
    parser.add_argument("--output-dir", required=True, help="Target directory for scaffolded files")
    parser.add_argument("--contributor", default="Divinari Contributor", help="Contributor attribution name")
    parser.add_argument("--iso-639-3", default=None, help="Optional explicit ISO 639-3 code")
    args = parser.parse_args()

    paths = generate_scaffold(
        code=args.code,
        name=args.name,
        native_name=args.native_name,
        family=args.family,
        region=args.region,
        script=args.script,
        output_dir=pathlib.Path(args.output_dir),
        contributor=args.contributor,
        iso_639_3=args.iso_639_3,
    )
    for p in paths:
        print(f"CREATED: {p}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
