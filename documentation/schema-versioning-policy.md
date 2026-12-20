# Schema Versioning Policy

Public JSON Schemas are stabilized at **`v1.0.0`** and follow Semantic Versioning (`MAJOR.MINOR.PATCH`):

- **Current Stable Release:** **`v1.0.0`** (Draft 2020-12, canonical `$id` prefix `https://divinari.app/schemas/v1/`)
- **MAJOR (`X.0.0`):** Breaking schema changes (renaming/removing properties or tightening enums on existing valid files). Requires a deprecation notice and parallel migration window.
- **MINOR (`1.X.0`):** Backward-compatible optional fields or expanded enum options. Existing `v1.0.0` files remain valid.
- **PATCH (`1.0.X`):** Clarifications to descriptions, error documentation, or validator bug fixes.

## Canonical `v1.0.0` Schemas

- `https://divinari.app/schemas/v1/language-metadata.schema.json`
- `https://divinari.app/schemas/v1/lexicon-entry.schema.json`
- `https://divinari.app/schemas/v1/example-sentence.schema.json`
- `https://divinari.app/schemas/v1/writing-system.schema.json`
- `https://divinari.app/schemas/v1/curriculum-unit.schema.json`
- `https://divinari.app/schemas/v1/heritage-contribution.schema.json`
- `https://divinari.app/schemas/v1/scripture-bundle.schema.json`

Every conforming document MUST declare `"schema_version": "1.0.0"`.
