"""Rubric 3: attested evidence never scores 0.

Rubric 2 (suite 0.2.0b4 and earlier) had two paths to lock-in score 0 for a
row whose verification_level is "attested", and the first three tests below
failed on it:

1. Any vector declared ``state: restore_tested`` without ``--verify-restores``
   (``_reference`` used ``RUBRIC["restore_tested"] == 0``, and
   ``build_exit_report`` kept that row when verify_restores was False).
2. ``contract_terms`` with every checklist term ``confirmed``
   (``TERM_SCORES["confirmed"]`` was 0).

Rubric 3 scores both 25, and exit-report.v3 makes the rule part of the format.
"""

import copy
import hashlib
import json
from importlib.resources import files
from pathlib import Path
from typing import Any

import jsonschema
import pytest

from ai_infrastructure_suite import exit_report
from ai_infrastructure_suite.exit_report import (
    ATTESTED_SCORE_FLOOR,
    CONTRACT_TERMS,
    VECTORS,
    build_exit_report,
)

ROOT = Path(__file__).resolve().parents[1]
V2_REPORT_0_2_0B4 = ROOT / "tests" / "fixtures" / "exit-report.v2.example.0.2.0b4.json"


def _schema(name: str) -> jsonschema.Draft202012Validator:
    schema = json.loads(
        files("ai_infrastructure_suite").joinpath(f"data/{name}").read_text(encoding="utf-8")
    )
    jsonschema.Draft202012Validator.check_schema(schema)
    return jsonschema.Draft202012Validator(schema)


def _write(tmp_path: Path, name: str, data: bytes) -> dict[str, str]:
    (tmp_path / name).write_bytes(data)
    return {"path": name, "sha256": hashlib.sha256(data).hexdigest()}


def _report(
    tmp_path: Path, vectors: dict[str, Any], *, verify_restores: bool = False
) -> dict[str, Any]:
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps({"schema_version": "exit-manifest.v1", "vectors": vectors}))
    return build_exit_report(manifest, verify_restores=verify_restores)


def _attested_zeros(report: dict[str, Any]) -> list[str]:
    return [
        name
        for name, row in report["vectors"].items()
        if row["score"] == 0 and row["verification_level"] == "attested"
    ]


# model_providers accepts only provider_inventory or inapplicable, so it is the
# one vector this path cannot reach.
RESTORE_REACHABLE = [vector for vector in VECTORS if vector != "model_providers"]


@pytest.mark.parametrize("vector", RESTORE_REACHABLE)
def test_attested_restore_record_does_not_score_zero(tmp_path: Path, vector: str) -> None:
    # Any non-empty bytes with a matching digest: the scanner checks nothing else.
    entry = {
        "state": "restore_tested",
        **_write(tmp_path, "restore.txt", b"we restored it, trust us"),
    }
    row = _report(tmp_path, {vector: entry})["vectors"][vector]
    assert row["verification_level"] == "attested"
    assert row["score"] != 0, f"{vector}: attested restore_tested record scored 0"
    assert (row["state"], row["score"]) == ("restore_attested", ATTESTED_SCORE_FLOOR)
    assert "--verify-restores" in row["reason"]


def test_attested_contract_terms_do_not_score_zero(tmp_path: Path) -> None:
    checklist = {
        "schema_version": "contract-terms-checklist.v1",
        "checklist": dict.fromkeys(CONTRACT_TERMS, "confirmed"),
    }
    entry = {"state": "attested", **_write(tmp_path, "terms.json", json.dumps(checklist).encode())}
    row = _report(tmp_path, {"contract_terms": entry})["vectors"]["contract_terms"]
    assert row["verification_level"] == "attested"
    assert row["score"] != 0, "contract_terms: an all-confirmed attested checklist scored 0"
    assert (row["state"], row["score"]) == ("attested", ATTESTED_SCORE_FLOOR)


def test_no_report_row_scores_zero_on_attested_evidence(tmp_path: Path) -> None:
    # The invariant itself, over one manifest that uses every attested route to 0.
    vectors: dict[str, Any] = {
        vector: {"state": "restore_tested", **_write(tmp_path, f"{vector}.txt", vector.encode())}
        for vector in RESTORE_REACHABLE
        if vector != "contract_terms"
    }
    checklist = {
        "schema_version": "contract-terms-checklist.v1",
        "checklist": dict.fromkeys(CONTRACT_TERMS, "confirmed"),
    }
    vectors["contract_terms"] = {
        "state": "attested",
        **_write(tmp_path, "terms.json", json.dumps(checklist).encode()),
    }
    assert _attested_zeros(_report(tmp_path, vectors)) == []


# --- the format: exit-report.v3 carries the rule; v2 stays readable ----------


def test_v3_schema_rejects_an_attested_zero_and_v2_accepted_it() -> None:
    v2, v3 = _schema("exit-report.v2.schema.json"), _schema("exit-report.v3.schema.json")
    rubric_2 = json.loads(V2_REPORT_0_2_0B4.read_text(encoding="utf-8"))
    attested_zero = copy.deepcopy(rubric_2)
    attested_zero["vectors"]["memory"] = {
        "state": "restore_tested",
        "score": 0,
        "verification_level": "attested",
        "reason": "Operator supplied a record of a successful restore and functional test.",
        "path": "restore.txt",
        "sha256": "0" * 64,
    }
    assert v2.is_valid(attested_zero)  # what rubric 2 allowed

    as_v3 = {**attested_zero, "schema_version": "exit-report.v3", "rubric_version": "3"}
    assert not v3.is_valid(as_v3)
    capped = copy.deepcopy(as_v3)
    capped["vectors"]["memory"].update(state="restore_attested", score=25)
    assert v3.is_valid(capped)
    # restore_tested now always means the scanner re-ran the restore.
    relabeled = copy.deepcopy(as_v3)
    relabeled["vectors"]["memory"].update(score=0, verification_level="verified (fake profiles)")
    assert v3.is_valid(relabeled)
    # And no other state may sit at 0 while attested.
    terms = copy.deepcopy(as_v3)
    terms["vectors"]["contract_terms"]["score"] = 0
    assert not v3.is_valid(terms)


def test_reports_written_under_rubric_2_still_validate_against_the_packaged_v2_schema() -> None:
    rubric_2 = json.loads(V2_REPORT_0_2_0B4.read_text(encoding="utf-8"))
    assert (rubric_2["schema_version"], rubric_2["rubric_version"]) == ("exit-report.v2", "2")
    assert _schema("exit-report.v2.schema.json").is_valid(rubric_2)
    assert not _schema("exit-report.v3.schema.json").is_valid(rubric_2)


def test_rubric_3_keeps_every_score_that_was_not_an_attested_zero() -> None:
    # Same manifest and evidence as the 0.2.0b4 example: no row was an attested
    # 0, so every score is unchanged. Only the labels and one reason text differ.
    rubric_2 = json.loads(V2_REPORT_0_2_0B4.read_text(encoding="utf-8"))
    rubric_3 = build_exit_report(ROOT / "docs" / "examples" / "exit-report" / "manifest.json")
    assert (rubric_3["schema_version"], rubric_3["rubric_version"]) == ("exit-report.v3", "3")
    assert {name: row["score"] for name, row in rubric_3["vectors"].items()} == {
        name: row["score"] for name, row in rubric_2["vectors"].items()
    }
    for name in VECTORS:
        if name != "contract_terms":
            assert rubric_3["vectors"][name] == rubric_2["vectors"][name], name


def test_the_guard_refuses_an_attested_zero_from_any_future_path(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    real = exit_report._reference

    def zero(root: Path, entry: object) -> dict[str, Any]:
        return {**real(root, entry), "score": 0}

    monkeypatch.setattr(exit_report, "_reference", zero)
    entry = {"state": "exported", **_write(tmp_path, "export.txt", b"export")}
    with pytest.raises(RuntimeError, match="attested evidence scored 0"):
        _report(tmp_path, {"prompts": entry})
