# Public Dictionary Read Specification (`v1.0.0`)

Divinari exposes strictly **read-only** public dictionary contracts backed by `https://divinari.app/api/dictionary`. The authoritative machine-readable OpenAPI 3.1.0 specification is published at [`openapi-v1.yaml`](./openapi-v1.yaml).

## Endpoints

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/api/dictionary/languages` | Supported public language tracks, scripts, and entry counts |
| `GET` | `/api/dictionary/search` | Search headwords, transliterations, and English glosses (`q`, optional `lang`, `limit`) |
| `GET` | `/api/dictionary/audio` | Retrieve pronunciation audio (`audio/mpeg`) for `text`, `lang`, and optional `voice` (`female`/`male`) |

## Attribution & Security Boundaries

- Open lexicon payloads include `attribution` (`license: "CC-BY-4.0"`, `source`, and `url`).
- Responses return standard `X-RateLimit-Limit`, `X-RateLimit-Remaining`, and `Cache-Control` headers.
- All endpoints are strictly read-only. **No public unauthenticated write endpoints exist or are planned.**
