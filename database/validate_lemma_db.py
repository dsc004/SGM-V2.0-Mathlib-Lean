#!/usr/bin/env python3
"""Validate the SGM lemma database without third-party dependencies."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "lemma_levels_07_09.json").read_text(encoding="utf-8"))
schema = json.loads((ROOT / "lemma_record.schema.json").read_text(encoding="utf-8"))

required = set(schema["required"])
allowed = set(schema["properties"])
seen = set()
records = data.get("records")
if not isinstance(records, list) or not records:
    raise SystemExit("FAIL: records must be a non-empty array")

for record in records:
    missing = required - record.keys()
    extra = record.keys() - allowed
    if missing:
        raise SystemExit(f"FAIL {record.get('id', '<unknown>')}: missing {sorted(missing)}")
    if extra:
        raise SystemExit(f"FAIL {record.get('id', '<unknown>')}: unexpected {sorted(extra)}")
    if record["id"] in seen:
        raise SystemExit(f"FAIL: duplicate id {record['id']}")
    seen.add(record["id"])
    if record["level"] not in (7, 8, 9):
        raise SystemExit(f"FAIL {record['id']}: level must be 7, 8 or 9")
    suffix = re.search(r"(\\d+)$", record["id"])
    if suffix is None or int(suffix.group(1)) != record["level"]:
        raise SystemExit(f"FAIL {record['id']}: ID suffix and level disagree")
    for dependency in record.get("dependencies", []):
        if dependency not in seen and dependency not in {r["id"] for r in records}:
            raise SystemExit(f"FAIL {record['id']}: unknown dependency {dependency}")

print(f"PASS: {len(records)} lemma records; unique IDs, level labels and dependency references valid.")
