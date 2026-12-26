"""Unit tests ensuring the Agent verifier itself does not produce false negatives."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from verifier_template import (
    assert_float_close,
    assert_strict_rounding,
    extract_answer_tag,
    find_property_by_name_and_type,
    parse_json_payload,
    retry_with_backoff,
)


def test_retry_with_backoff_recovers_after_eventual_consistency() -> None:
    calls = {"count": 0}
    delays: list[float] = []

    def flaky_query() -> dict:
        calls["count"] += 1
        return {"items": ["db-1"]} if calls["count"] >= 3 else {"items": []}

    result = retry_with_backoff(
        flaky_query,
        predicate=lambda r: len(r["items"]) > 0,
        max_attempts=5,
        initial_delay=0.1,
        backoff_factor=2.0,
        sleep_fn=delays.append,
    )
    assert result == {"items": ["db-1"]}
    assert calls["count"] == 3
    assert delays == [0.1, 0.2]


def test_parse_json_payload_inside_answer_and_code_fence() -> None:
    raw = '<answer>\n```json\n{"status": "PASS", "score": 0.98}\n```\n</answer>'
    assert extract_answer_tag(raw) is not None
    assert parse_json_payload(raw) == {"status": "PASS", "score": 0.98}


def test_numeric_tolerance_and_strict_rounding() -> None:
    assert assert_float_close(10.015, 10.0, tol=0.02)
    assert not assert_float_close(10.05, 10.0, tol=0.02)
    assert assert_strict_rounding(12.34, digits=2)
    assert not assert_strict_rounding(12.345, digits=2)


def test_find_property_by_name_and_type_disambiguates_duplicate_types() -> None:
    schema = {
        "Type": {"type": "select", "select": {"name": "Server"}},
        "Action Status": {"type": "select", "select": {"name": "Decommission"}},
    }
    matched = find_property_by_name_and_type(schema, keyword="status", expected_type="select")
    assert matched is not None
    name, prop = matched
    assert name == "Action Status"
    assert prop["select"]["name"] == "Decommission"
