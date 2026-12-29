# SPDX-License-Identifier: Apache-2.0
"""Deterministic TypeScript & Dart model generator from Divinari Schema v1.0.0 contracts."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCHEMAS_DIR = ROOT / "schemas"
TS_OUT_DIR = ROOT / "packages" / "typescript"
DART_OUT_DIR = ROOT / "packages" / "dart"


def _pascal_case(name: str) -> str:
    parts = re.split(r"[^a-zA-Z0-9]+", name)
    return "".join(p[:1].upper() + p[1:] for p in parts if p)


def _camel_case(name: str) -> str:
    pascal = _pascal_case(name)
    return pascal[:1].lower() + pascal[1:] if pascal else name


def _safe_dart_ident(name: str) -> str:
    ident = _camel_case(name)
    reserved = {"class", "enum", "default", "switch", "return", "void", "null", "true", "false", "var", "final", "const"}
    if ident in reserved:
        return f"{ident}Value"
    return ident


def _ts_type(prop: dict[str, Any], nested_name: str, extra_interfaces: list[tuple[str, dict[str, Any]]]) -> str:
    if "enum" in prop and all(isinstance(v, str) for v in prop["enum"]):
        return " | ".join(json.dumps(v) for v in prop["enum"])
    t = prop.get("type")
    if isinstance(t, list):
        non_null = [x for x in t if x != "null"]
        has_null = "null" in t
        base = " | ".join(_ts_type({**prop, "type": x}, nested_name, extra_interfaces) for x in non_null) or "unknown"
        return f"{base} | null" if has_null else base
    if t == "string":
        return "string"
    if t in ("integer", "number"):
        return "number"
    if t == "boolean":
        return "boolean"
    if t == "array":
        items = prop.get("items")
        if isinstance(items, dict):
            item_t = _ts_type(items, f"{nested_name}Item", extra_interfaces)
            if " | " in item_t:
                return f"Array<{item_t}>"
            return f"{item_t}[]"
        return "unknown[]"
    if t == "object":
        if prop.get("properties"):
            extra_interfaces.append((nested_name, prop))
            return nested_name
        return "Record<string, unknown>"
    return "unknown"


def _dart_type(prop: dict[str, Any], nested_name: str, extra_classes: list[tuple[str, dict[str, Any]]]) -> tuple[str, bool]:
    """Return (dart_type_without_nullable_suffix, allows_null)."""
    t = prop.get("type")
    allows_null = False
    if isinstance(t, list):
        allows_null = "null" in t
        non_null = [x for x in t if x != "null"]
        t = non_null[0] if non_null else "object"
    if t == "string":
        return "String", allows_null
    if t == "integer":
        return "int", allows_null
    if t == "number":
        return "double", allows_null
    if t == "boolean":
        return "bool", allows_null
    if t == "array":
        items = prop.get("items")
        if isinstance(items, dict):
            item_t, item_null = _dart_type(items, f"{nested_name}Item", extra_classes)
            return f"List<{item_t}{'?' if item_null else ''}>", allows_null
        return "List<dynamic>", allows_null
    if t == "object":
        if prop.get("properties"):
            extra_classes.append((nested_name, prop))
            return nested_name, allows_null
        return "Map<String, dynamic>", allows_null
    return "dynamic", allows_null


def _render_ts_interface(name: str, schema: dict[str, Any], out: list[str]) -> None:
    props: dict[str, Any] = schema.get("properties", {})
    required = set(schema.get("required", []))
    nested: list[tuple[str, dict[str, Any]]] = []
    field_lines: list[str] = []
    for k, v in props.items():
        if not isinstance(v, dict):
            continue
        ts_t = _ts_type(v, f"{name}{_pascal_case(k)}", nested)
        opt = "" if k in required else "?"
        key_str = k if re.match(r"^[A-Za-z_$][A-Za-z0-9_$]*$", k) else json.dumps(k)
        field_lines.append(f"  {key_str}{opt}: {ts_t};")
    for n_name, n_schema in nested:
        _render_ts_interface(n_name, n_schema, out)
    out.append(f"export interface {name} {{")
    out.extend(field_lines or ["  [key: string]: unknown;"])
    out.append("}")
    out.append("")


def generate_typescript(schemas: list[tuple[str, dict[str, Any]]]) -> str:
    lines = [
        "// SPDX-License-Identifier: Apache-2.0",
        "// GENERATED FILE — DO NOT EDIT MANUALLY.",
        "// Run `python codegen/generate_models.py` to regenerate from schemas/*.schema.json.",
        "",
        "export const DIVINARI_SCHEMA_VERSION = \"1.0.0\" as const;",
        "",
    ]
    for stem, schema in schemas:
        type_name = _pascal_case(stem)
        desc = schema.get("description") or schema.get("title") or stem
        lines.append(f"/** {desc} */")
        _render_ts_interface(type_name, schema, lines)
    return "\n".join(lines).rstrip() + "\n"


def _dart_from_json_expr(raw_expr: str, dart_t: str, required: bool, allows_null: bool) -> str:
    is_nullable = (not required) or allows_null
    if dart_t == "String":
        return f"{raw_expr} as String?" if is_nullable else f"{raw_expr} as String"
    if dart_t == "int":
        return f"({raw_expr} as num?)?.toInt()" if is_nullable else f"({raw_expr} as num).toInt()"
    if dart_t == "double":
        return f"({raw_expr} as num?)?.toDouble()" if is_nullable else f"({raw_expr} as num).toDouble()"
    if dart_t == "bool":
        return f"{raw_expr} as bool?" if is_nullable else f"{raw_expr} as bool"
    if dart_t.startswith("List<") and dart_t.endswith(">"):
        inner = dart_t[5:-1]
        if inner in ("String", "int", "double", "bool", "dynamic"):
            cast = f"({raw_expr} as List<dynamic>).cast<{inner}>()"
            return f"{raw_expr} == null ? null : {cast}" if is_nullable else cast
        if inner == "Map<String, dynamic>":
            expr = f"({raw_expr} as List<dynamic>).map((e) => Map<String, dynamic>.from(e as Map)).toList()"
            return f"{raw_expr} == null ? null : {expr}" if is_nullable else expr
        expr = f"({raw_expr} as List<dynamic>).map((e) => {inner}.fromJson(Map<String, dynamic>.from(e as Map))).toList()"
        return f"{raw_expr} == null ? null : {expr}" if is_nullable else expr
    if dart_t == "Map<String, dynamic>":
        expr = f"Map<String, dynamic>.from({raw_expr} as Map)"
        return f"{raw_expr} == null ? null : {expr}" if is_nullable else expr
    if dart_t == "dynamic":
        return raw_expr
    expr = f"{dart_t}.fromJson(Map<String, dynamic>.from({raw_expr} as Map))"
    return f"{raw_expr} == null ? null : {expr}" if is_nullable else expr


def _dart_to_json_expr(ident: str, dart_t: str, required: bool, allows_null: bool) -> str:
    is_nullable = (not required) or allows_null
    if dart_t in ("String", "int", "double", "bool", "dynamic", "Map<String, dynamic>"):
        return ident
    if dart_t.startswith("List<") and dart_t.endswith(">"):
        inner = dart_t[5:-1]
        if inner in ("String", "int", "double", "bool", "dynamic", "Map<String, dynamic>"):
            return ident
        return f"{ident}?.map((e) => e.toJson()).toList()" if is_nullable else f"{ident}.map((e) => e.toJson()).toList()"
    return f"{ident}?.toJson()" if is_nullable else f"{ident}.toJson()"


def _render_dart_class(name: str, schema: dict[str, Any], out: list[str]) -> None:
    props: dict[str, Any] = schema.get("properties", {})
    required = set(schema.get("required", []))
    nested: list[tuple[str, dict[str, Any]]] = []
    fields: list[tuple[str, str, str, bool, bool]] = []
    for k, v in props.items():
        if not isinstance(v, dict):
            continue
        dart_t, allows_null = _dart_type(v, f"{name}{_pascal_case(k)}", nested)
        fields.append((k, _safe_dart_ident(k), dart_t, k in required, allows_null))
    for n_name, n_schema in nested:
        _render_dart_class(n_name, n_schema, out)

    out.append(f"class {name} {{")
    for _, ident, dart_t, req, allows_null in fields:
        nullable = "?" if ((not req) or allows_null) and dart_t != "dynamic" else ""
        out.append(f"  final {dart_t}{nullable} {ident};")
    out.append("")
    if fields:
        out.append(f"  const {name}({{")
        for _, ident, _, req, allows_null in fields:
            prefix = "required " if (req and not allows_null) else ""
            out.append(f"    {prefix}this.{ident},")
        out.append("  });")
    else:
        out.append(f"  const {name}();")
    out.append("")
    out.append(f"  factory {name}.fromJson(Map<String, dynamic> json) {{")
    out.append(f"    return {name}(")
    for k, ident, dart_t, req, allows_null in fields:
        expr = _dart_from_json_expr(f"json['{k}']", dart_t, req, allows_null)
        out.append(f"      {ident}: {expr},")
    out.append("    );")
    out.append("  }")
    out.append("")
    out.append("  Map<String, dynamic> toJson() {")
    out.append("    return {")
    for k, ident, dart_t, req, allows_null in fields:
        val = _dart_to_json_expr(ident, dart_t, req, allows_null)
        if not req:
            out.append(f"      if ({ident} != null) '{k}': {val},")
        else:
            out.append(f"      '{k}': {val},")
    out.append("    };")
    out.append("  }")
    out.append("}")
    out.append("")


def generate_dart(schemas: list[tuple[str, dict[str, Any]]]) -> str:
    lines = [
        "// SPDX-License-Identifier: Apache-2.0",
        "// GENERATED FILE — DO NOT EDIT MANUALLY.",
        "// Run `python codegen/generate_models.py` to regenerate from schemas/*.schema.json.",
        "",
        "const String kDivinariSchemaVersion = '1.0.0';",
        "",
    ]
    for stem, schema in schemas:
        cls_name = _pascal_case(stem)
        desc = schema.get("description") or schema.get("title") or stem
        lines.append(f"/// {desc}")
        _render_dart_class(cls_name, schema, lines)
    return "\n".join(lines).rstrip() + "\n"


def _load_schemas(schemas_dir: pathlib.Path) -> list[tuple[str, dict[str, Any]]]:
    result: list[tuple[str, dict[str, Any]]] = []
    for path in sorted(schemas_dir.glob("*.schema.json")):
        stem = path.name.removesuffix(".schema.json")
        result.append((stem, json.loads(path.read_text(encoding="utf-8"))))
    return result


def build_artifacts(schemas_dir: pathlib.Path = SCHEMAS_DIR) -> dict[pathlib.Path, str]:
    schemas = _load_schemas(schemas_dir)
    ts_pkg = json.dumps(
        {
            "name": "@divinari/open-data-models",
            "version": "1.0.0",
            "description": "Generated TypeScript interfaces for Divinari open-data schemas v1.0.0.",
            "license": "Apache-2.0",
            "types": "src/models.ts",
            "main": "src/models.ts",
        },
        indent=2,
    ) + "\n"
    dart_pubspec = (
        "name: divinari_open_data_models\n"
        "description: Generated Dart models for Divinari open-data schemas v1.0.0.\n"
        "version: 1.0.0\n"
        "environment:\n"
        "  sdk: '>=3.0.0 <4.0.0'\n"
    )
    return {
        TS_OUT_DIR / "package.json": ts_pkg,
        TS_OUT_DIR / "src" / "models.ts": generate_typescript(schemas),
        DART_OUT_DIR / "pubspec.yaml": dart_pubspec,
        DART_OUT_DIR / "lib" / "divinari_models.dart": generate_dart(schemas),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate typed TS & Dart models from Schema v1.0.0 contracts.")
    parser.add_argument("--check", action="store_true", help="Exit non-zero if checked-in generated files are stale.")
    args = parser.parse_args(argv)

    artifacts = build_artifacts()
    drifted: list[pathlib.Path] = []
    for path, content in artifacts.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                drifted.append(path)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
            print(f"GENERATED: {path.relative_to(ROOT)}")

    if args.check:
        if drifted:
            for p in drifted:
                print(f"DRIFT: {p.relative_to(ROOT)}", file=sys.stderr)
            print("Run `python codegen/generate_models.py` to update generated models.", file=sys.stderr)
            return 1
        print(f"OK: {len(artifacts)} generated model files are up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
