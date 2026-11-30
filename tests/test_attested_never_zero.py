"""Audit: "never score 0 on attested evidence" (workspace rule, CLAUDE.md).

These tests FAIL on rubric 2 as shipped (0.2.0b4). They prove two paths that
produce lock-in score 0 for a row whose verification_level is "attested":

1. Any vector declared ``state: restore_tested`` without ``--verify-restores``
   (exit_report._reference -> RUBRIC["restore_tested"] == 0, and
   build_exit_report keeps that row unchanged when verify_restores is False).
2. ``contract_terms`` with every checklist term ``confirmed``
   (exit_report.TERM_SCORES["confirmed"] == 0 in _contract_terms_reference).

Audit branch only: no behavior is changed here.
"""

import hashlib
import json
from pathlib import Path
from typing import Any

import pytest

from ai_infrastructure_suite.exit_report import CONTRACT_TERMS, VECTORS, build_exit_report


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


def test_attested_contract_terms_do_not_score_zero(tmp_path: Path) -> None:
    checklist = {
        "schema_version": "contract-terms-checklist.v1",
        "checklist": dict.fromkeys(CONTRACT_TERMS, "confirmed"),
    }
    entry = {"state": "attested", **_write(tmp_path, "terms.json", json.dumps(checklist).encode())}
    row = _report(tmp_path, {"contract_terms": entry})["vectors"]["contract_terms"]
    assert row["verification_level"] == "attested"
    assert row["score"] != 0, "contract_terms: an all-confirmed attested checklist scored 0"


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
