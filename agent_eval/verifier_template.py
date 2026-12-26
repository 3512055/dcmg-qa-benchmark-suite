"""Generic Python verification utilities for LLM Agent evaluation benchmarks.

Self-explanatory design:
- Background: LLM Agent outputs are non-deterministic and remote SaaS APIs
  often exhibit asynchronous indexing lag, causing false negatives (flaky tests).
- Mechanism: Pure standard-library helpers providing bounded backoff retry,
  multi-format `<answer>` extraction (JSON/XML/Markdown), strict numeric
  tolerance/rounding assertions, and dual-key field lookup (name + type).
"""

from __future__ import annotations

import json
import re
import time
from typing import Any, Callable, Optional, TypeVar

T = TypeVar("T")


def retry_with_backoff(
    fn: Callable[[], T],
    predicate: Callable[[T], bool],
    max_attempts: int = 5,
    initial_delay: float = 0.05,
    backoff_factor: float = 2.0,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> T:
    """Retry a callable until `predicate(result)` returns True or attempts run out."""
    delay = initial_delay
    last_result: Any = None
    for attempt in range(1, max_attempts + 1):
        last_result = fn()
        if predicate(last_result):
            return last_result
        if attempt < max_attempts:
            sleep_fn(delay)
            delay *= backoff_factor
    return last_result


def extract_answer_tag(text: str) -> Optional[str]:
    """Extract content inside `<answer>...</answer>` tags (case-insensitive)."""
    match = re.search(r"<answer>\s*(.*?)\s*</answer>", text, flags=re.IGNORECASE | re.DOTALL)
    return match.group(1).strip() if match else None


def parse_json_payload(text: str) -> dict[str, Any]:
    """Extract JSON object from `<answer>` or fenced code block."""
    raw = extract_answer_tag(text) or text
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", raw, flags=re.IGNORECASE | re.DOTALL)
    if fenced:
        raw = fenced.group(1)
    return json.loads(raw)


def assert_float_close(actual: float, expected: float, tol: float = 0.02) -> bool:
    """Check floating-point closeness within a configurable tolerance."""
    return abs(float(actual) - float(expected)) < tol


def assert_strict_rounding(value: float, digits: int = 2) -> bool:
    """Ensure a numeric value conforms to strict decimal rounding (e.g. financial)."""
    return round(float(value), digits) == float(value)


def find_property_by_name_and_type(
    properties: dict[str, dict[str, Any]],
    keyword: str,
    expected_type: str,
) -> Optional[tuple[str, dict[str, Any]]]:
    """Locate a database property using both name keyword and schema type.

    Prevents false negatives when multiple columns share the same type
    (e.g., both `Type` and `Action Status` are `select`).
    """
    kw = keyword.lower()
    for name, prop in properties.items():
        if prop.get("type") == expected_type and kw in name.lower():
            return name, prop
    return None
