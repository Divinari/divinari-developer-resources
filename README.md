<!-- Brand Tokens: Dark Teal #0A1A1D | Gold #FFD700 | Royal Purple #6A1B9A | Fonts: Poppins & Lora -->

# Divinari Developer Resources

**Where faith meets fluency.**  
*Learn languages. Discover heritage. Grow in faith.*

`divinari-developer-resources` publishes stabilized **`v1.0.0`** Draft 2020-12 JSON Schemas, the read-only **Public Dictionary OpenAPI v1** specification, clean-room technical specifications, synthetic valid/invalid fixtures, a standalone Python 3 validator CLI with Unicode NFC/LF diagnostics, and a contributor pack scaffold generator for Divinari's **public open data formats**.

> **Proprietary Application Notice:** Divinari (`https://divinari.app`) is a commercially operated, proprietary platform. This repository publishes **only** intentionally supported open-data specifications and validation tooling. It contains **no** Flutter application source code, backend APIs, encryption/signing formats or keys, Firebase config, AI tutoring prompts, or subscription logic.

---

## Contents

- `schemas/` — Stable **`v1.0.0`** JSON Schema (Draft 2020-12, `$id: https://divinari.app/schemas/v1/*.schema.json`) definitions for `language-metadata`, `lexicon-entry`, `example-sentence`, `writing-system`, `curriculum-unit`, `heritage-contribution`, and `scripture-bundle`
- `api-documentation/` — Read-only **Public Dictionary OpenAPI 3.1.0** spec ([`openapi-v1.yaml`](./api-documentation/openapi-v1.yaml)) and human-readable contract
- `specifications/` — Clean-room conceptual models (`concept-hub-model`, `[0.0, 1.0]` vector strokes, CEFR/ACTFL alignment, and contribution/provenance envelopes)
- `validator/` — Zero-credential Python 3 CLI validator (`divinari_validate.py` with line/column/codepoint NFC, CRLF, BOM, and `--json` diagnostics), contributor pack scaffold generator (`divinari_scaffold.py`), and `pytest` suite (`validator/tests/`)
- `examples/` — 100% synthetic valid and negative edge-case test fixtures
- `bundle-formats/`, `integration-guides/`, and `documentation/` — Public contribution package formats, SemVer `v1.0.0` policy, and onboarding docs

---

## Quick Start

```bash
python3 -m pip install -r validator/requirements.txt

# Validate a contribution file (human-readable or --json output)
python3 validator/divinari_validate.py --schema schemas/lexicon-entry.schema.json examples/valid-lexicon-tl.json
python3 validator/divinari_validate.py --json --schema schemas/writing-system.schema.json examples/valid-writing-system-baybayin.json

# Scaffold a new CC-BY-4.0 language contribution pack (passes validator out of the box)
python3 validator/divinari_scaffold.py \
  --code ceb \
  --name Cebuano \
  --native-name Sinugboanon \
  --family Austronesian \
  --region "Central Visayas, Philippines" \
  --script Latin \
  --output-dir /tmp/ceb-pack

# Run automated tests
pytest -q validator/tests/
```

---

## Featured Free Language & Linguistic Resources

Reference web endpoints and interactive tools showcasing the schemas and read-only Public Dictionary OpenAPI v1 specification:

- **Dictionary & Bilingual Pairs:** [Multilingual Dictionary](https://divinari.app/tools/dictionary/) • [English ↔ Ibanag](https://divinari.app/tools/dictionary/pairs/english-to-ibanag/) • [English ↔ Aklanon](https://divinari.app/tools/dictionary/pairs/english-to-aklanon/) • [English ↔ Ilocano](https://divinari.app/tools/dictionary/pairs/english-to-ilocano/) • [English ↔ Hiligaynon](https://divinari.app/tools/dictionary/pairs/english-to-hiligaynon/)
- **Language & Heritage Guides:** [Ibanag](https://divinari.app/languages/ibanag/) • [Bisayan / Visayan Languages Guide](https://divinari.app/blog/visayan-dialects/) • [Hebrew](https://divinari.app/languages/hebrew/) • [Swahili](https://divinari.app/languages/swahili/) • [Okinawan](https://divinari.app/languages/okinawan/)
- **Interactive Linguistic Tools:** [Baybayin Converter](https://divinari.app/tools/baybayin/) • [147-Language Verb Explorer](https://divinari.app/tools/verbs/) • [Heritage Showcases](https://divinari.app/heritage/)

---

## Licensing, Contributions & Security

- Code, schemas, specifications, and tooling: **Apache License, Version 2.0** ([LICENSE](./LICENSE), [NOTICE](./NOTICE)).
- All contributions require **Developer Certificate of Origin (DCO 1.1)** sign-off (`git commit -s`; see [CONTRIBUTING.md](./CONTRIBUTING.md)) and adhere to [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md).
- Trademarks and Hummingbird marks remain **All Rights Reserved** ([TRADEMARK.md](./TRADEMARK.md)).
- Vulnerability reporting: [SECURITY.md](./SECURITY.md).
