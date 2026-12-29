# Running CI Validation Locally & in GitHub Actions

## Local CLI

Run directly from a checkout:

```bash
python3 validator/divinari_validate.py --schema schemas/lexicon-entry.schema.json examples/valid-lexicon-tl.json
python3 validator/divinari_validate.py --json --schema schemas/writing-system.schema.json examples/valid-writing-system-baybayin.json
```

Or install as a local Python package (`divinari-validator`):

```bash
python3 -m pip install -e .
divinari-validate --schema schemas/lexicon-entry.schema.json examples/valid-lexicon-tl.json
divinari-scaffold --code ceb --name Cebuano --native-name Sinugboanon --family Austronesian --region "Central Visayas, Philippines" --script Latin --output-dir /tmp/ceb-pack
```

## Reusable GitHub Action (`divinari-validate-action`)

External repositories and community forks can validate contributions with a single composite step:

```yaml
name: Validate Divinari Contributions

on:
  pull_request:

permissions:
  contents: read

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1

      - name: Validate Lexicon Entries
        uses: Divinari/divinari-developer-resources@main
        with:
          schema: schemas/lexicon-entry.schema.json
          files: "languages/*/lexicon/*.json"
          check: all
          json: "true"
```

### Supported Inputs

| Input | Required | Default | Description |
| --- | --- | --- | --- |
| `schema` | Yes | — | Path to a Draft 2020-12 JSON Schema (workspace path or built-in `schemas/*.schema.json`) |
| `files` | Yes | — | Space-separated file paths or glob patterns |
| `check` | No | `all` | Profile: `all`, `syntax-and-encoding`, `schema`, `duplicates-and-spans`, `provenance-and-license`, `anti-synthetic`, `formatting`, `strokes` |
| `json` | No | `false` | Set `"true"` for machine-readable JSON diagnostics (Unicode NFC, LF, BOM, stroke bounds) |
| `python-version` | No | `3.12` | Python version installed inside the runner |

All checks enforce read-only CI tokens (`permissions: contents: read`) with full 40-character pinned Action commit SHAs.
