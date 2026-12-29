# Public Dictionary API v1 — Quickstart Examples

Base URL: `https://divinari.app`  
Specification: [`openapi-v1.yaml`](./openapi-v1.yaml) • Interactive Explorer: [`explorer.html`](./explorer.html)

All public endpoints are **strictly read-only**, return standard `X-RateLimit-Limit`, `X-RateLimit-Remaining`, and `Cache-Control` headers, and include `CC-BY-4.0` attribution metadata on lexicon payloads.

## Rate Limits, Caching & Pagination

- **Rate limit:** `60` requests/minute per IP (`Retry-After` returned on `HTTP 429`).
- **Caching:** Public read responses carry `Cache-Control: public, max-age=3600` (longer for cached audio streams).
- **Result sizing:** `/api/dictionary/search` supports `limit` (`1`–`50`, default `20`). Filter by ISO 639-1 / ISO 639-3 code via `lang`.
- **Audio streaming:** `/api/dictionary/audio` returns `audio/mpeg` (`voice=female` or `voice=male`).

---

## Live Endpoint Notes

Verified against `https://divinari.app`:
- `GET /api/dictionary/search?q=salamat&lang=tl` — **HTTP 200** (`application/json`)
- `GET /api/dictionary/audio?text=salamat&lang=tl` — **HTTP 200** (`audio/mpeg`)
- `GET /api/dictionary/languages` — specified in `openapi-v1.yaml`; currently returns **HTTP 404** pending gateway deployment (track in our weekly live endpoint contract check).

## `curl`

```bash
# Search Tagalog headword (live HTTP 200)
curl -sS "https://divinari.app/api/dictionary/search?q=salamat&lang=tl&limit=5"

# Download pronunciation audio (MP3, live HTTP 200)
curl -sSL -o salamat.mp3 "https://divinari.app/api/dictionary/audio?text=salamat&lang=tl&voice=female"

# List supported languages (target v1.0.0 contract)
curl -sS "https://divinari.app/api/dictionary/languages"
```

## TypeScript (Node 18+ / Browser)

```ts
const res = await fetch(
  "https://divinari.app/api/dictionary/search?q=salamat&lang=tl&limit=5"
);
if (!res.ok) throw new Error(`HTTP ${res.status}`);
const data = await res.json();
console.log(data.results.slice(0, 3));
```

## Python

```python
import urllib.request, json

url = "https://divinari.app/api/dictionary/search?q=salamat&lang=tl&limit=5"
with urllib.request.urlopen(url, timeout=10) as resp:
    payload = json.loads(resp.read().decode("utf-8"))
print(payload["results"][:3])
```

## Dart / Flutter

```dart
import 'dart:convert';
import 'package:http/http.dart' as http;

Future<void> main() async {
  final uri = Uri.https('divinari.app', '/api/dictionary/search', {
    'q': 'salamat',
    'lang': 'tl',
    'limit': '5',
  });
  final response = await http.get(uri);
  if (response.statusCode != 200) {
    throw Exception('HTTP ${response.statusCode}');
  }
  final decoded = jsonDecode(response.body) as Map<String, dynamic>;
  print(decoded['results']);
}
```
