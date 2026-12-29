# Typed TypeScript & Dart Model Packages (`v1.0.0`)

Typed model packages are generated deterministically from the 7 stabilized Draft 2020-12 JSON Schemas in `schemas/*.schema.json`:

- **TypeScript:** `packages/typescript/src/models.ts` (`@divinari/open-data-models`)
- **Dart / Flutter:** `packages/dart/lib/divinari_models.dart` (`divinari_open_data_models`)

## Regenerate & Drift Check

```bash
# Regenerate after an approved schema update
python3 codegen/generate_models.py

# Verify zero drift (runs automatically in CI)
python3 codegen/generate_models.py --check
```

## TypeScript Usage

```ts
import type { LexiconEntry } from "@divinari/open-data-models";

const dataset: LexiconEntry = {
  schema_version: "1.0.0",
  language_code: "tl",
  translation_language_code: "en",
  license: "CC-BY-4.0",
  origin_type: "native_speaker",
  source_citation: "Community Pilot",
  contributors: ["Example Reviewer"],
  entries: [],
};
```

## Dart / Flutter Usage

```dart
import 'package:divinari_open_data_models/divinari_models.dart';

final parsed = LexiconEntry.fromJson(jsonMap);
print(parsed.languageCode);
```
