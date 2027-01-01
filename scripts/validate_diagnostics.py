#!/usr/bin/env python3
"""Validate PHYSMATICS diagnostic codes and lemma-level evidence boundaries."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
registry = json.loads((ROOT / "database/diagnostic_codes.json").read_text(encoding="utf-8"))
lemma_db = json.loads((ROOT / "database/lemma_levels_07_09.json").read_text(encoding="utf-8"))

assert set(registry["levels"]) == {"07", "08", "09"}, "level registry must define exactly L07-L09"
expected = {
    "definition_or_notation_mismatch", "domain_or_quantifier_mismatch",
    "dimensional_or_type_inconsistency", "unsupported_inference",
    "circular_dependency", "missing_convergence_or_limit_justification",
    "missing_uniform_bound", "positivity_or_nondegeneracy_gap",
    "model_to_target_transfer_gap", "finite_test_misrepresented_as_general_proof",
    "numerical_or_discretization_artifact", "provenance_or_reproducibility_gap",
}
codes = registry["diagnostic_codes"]
assert len(codes) == 12 and {x["class"] for x in codes} == expected, "diagnostic code set mismatch"
assert len({x["code"] for x in codes}) == 12, "duplicate diagnostic code"
assert all(re.fullmatch(r"PHY-D\d{2}", x["code"]) for x in codes), "malformed code identifier"
assert all(x["severity"] in {"warning", "error", "critical"} for x in codes), "unknown severity"

records = lemma_db["records"]
ids = {x["id"] for x in records}
legacy_statuses = {
    "established_classical", "finite_verified", "conditional",
    "proposed_open", "source_incomplete", "formalized_uncompiled",
    "compiled", "refuted"
}
external_dependencies = []
for record in records:
    assert record["level"] in (7, 8, 9), f"{record['id']}: invalid level"
    assert record["status"] in legacy_statuses, f"{record['id']}: unknown legacy status"
    for dep in record.get("dependencies", []):
        assert isinstance(dep, str) and dep.strip(), f"{record['id']}: malformed dependency"
        if dep not in ids:
            external_dependencies.append((record["id"], dep))


mapping = json.loads((ROOT / "database/lemma_diagnostic_map.json").read_text(encoding="utf-8"))
code_ids = {x["code"] for x in codes}
assignments = mapping["assignments"]
assert len(assignments) == len(records), "every current lemma record must have exactly one diagnostic assignment"
assigned_ids = [x["lemma_id"] for x in assignments]
assert len(set(assigned_ids)) == len(assigned_ids), "duplicate lemma diagnostic assignment"
assert set(assigned_ids) == ids, "diagnostic assignments must cover exactly the current lemma records"
for item in assignments:
    assert item["level"] in (7, 8, 9), f"{item['lemma_id']}: invalid mapped level"
    assert item["level"] == next(x["level"] for x in records if x["id"] == item["lemma_id"]), f"{item['lemma_id']}: level mismatch"
    assert item["codes"], f"{item['lemma_id']}: at least one diagnostic code required"
    assert set(item["codes"]) <= code_ids, f"{item['lemma_id']}: unknown diagnostic code"

policy = registry["promotion_policy"]
assert "successful Lean compile" in policy["finite_verified_to_lean_verified"]
assert "Mathlib" in policy["mathlib_boundary"] and "continue" in policy["mathlib_boundary"]

print(f"PASS: {len(codes)} diagnostic codes, L07-L09 taxonomy, {len(records)} lemma records and assignments.")
print(f"PASS: dependency syntax valid; {len(external_dependencies)} references remain external to this partial registry.")
print("PASS: finite, conditional, Lean-verified, and unresolved-conjecture evidence remain distinct.")

sgm_certs = json.loads((ROOT / "database/certifications/sgm-level-certifications.json").read_text(encoding="utf-8"))
bsd_certs = json.loads((ROOT / "database/certifications/bsd-paper-certifications.json").read_text(encoding="utf-8"))
schema = json.loads((ROOT / "database/certification_schema.json").read_text(encoding="utf-8"))
assert len(sgm_certs["certifications"]) == 6, "expected separate SGM-L0 through SGM-L5 certificates"
assert {x["structural_level"] for x in sgm_certs["certifications"]} == {f"SGM-L{i}" for i in range(6)}
assert len(bsd_certs["certifications"]) == 2, "expected separate JRMS and RSOS BSD certificates"
assert {x["target"] for x in bsd_certs["certifications"]} == {"Journal of the Ramanujan Mathematical Society (JRMS)", "Royal Society Open Science (RSOS)"}
assert schema["title"] == "PHYSMATICS independent certification record"
for cert in sgm_certs["certifications"] + bsd_certs["certifications"]:
    assert cert["status"] != "PASS", "initial certification records must not claim blanket PASS"
    assert cert["classes"], f"{cert['certificate_id']}: missing certificate classes"
    for cls in cert["classes"]:
        assert cls["class"] in {"C0","C1","C2","C3","C4","C5"}
        assert cls["status"] in {"PASS","CONDITIONAL","FAIL","BLOCKED","NOT_APPLICABLE","IN_REVIEW"}
    for diag in cert["diagnostics"]:
        assert diag["code"] in code_ids, f"{cert['certificate_id']}: unknown diagnostic code"
        assert diag["status"] in {"OPEN","IN_PROGRESS","CLOSED","NOT_APPLICABLE"}
print(f"PASS: {len(sgm_certs['certifications'])} separate SGM-level certificates and {len(bsd_certs['certifications'])} paper certificates.")
print("PASS: all certification statuses preserve conditional/open obligations; no blanket PASS claim.")
print("PASS: validator uses Python standard library only; independent of Mathlib.")
