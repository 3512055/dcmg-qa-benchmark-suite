"""Data quality contract checks for paired visible-infrared detection datasets.

Validates:
1. Paired file completeness (RGB and IR filenames match 1:1).
2. Normalized YOLO bounding boxes lie strictly within [0, 1] with positive width/height.
3. Class IDs stay within the configured label vocabulary.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class YoloBox:
    class_id: int
    x_center: float
    y_center: float
    width: float
    height: float


def validate_pairs(rgb_stems: Iterable[str], ir_stems: Iterable[str]) -> tuple[set[str], set[str]]:
    """Return (missing_in_ir, missing_in_rgb)."""
    rgb_set = set(rgb_stems)
    ir_set = set(ir_stems)
    return rgb_set - ir_set, ir_set - rgb_set


def validate_yolo_box(box: YoloBox, num_classes: int) -> list[str]:
    """Return list of contract violations for a single normalized YOLO box."""
    errors: list[str] = []
    if not (0 <= box.class_id < num_classes):
        errors.append(f"invalid class_id={box.class_id}")
    for field_name in ("x_center", "y_center", "width", "height"):
        val = getattr(box, field_name)
        if not (0.0 <= val <= 1.0):
            errors.append(f"{field_name}={val} out of [0, 1]")
    if box.width <= 0.0 or box.height <= 0.0:
        errors.append("box width/height must be positive")
    return errors


def test_paired_dataset_contract() -> None:
    missing_ir, missing_rgb = validate_pairs(
        rgb_stems=["0001", "0002", "0003"],
        ir_stems=["0001", "0002", "0003"],
    )
    assert not missing_ir
    assert not missing_rgb


def test_paired_dataset_detects_orphans() -> None:
    missing_ir, missing_rgb = validate_pairs(
        rgb_stems=["0001", "0002"],
        ir_stems=["0001", "0003"],
    )
    assert missing_ir == {"0002"}
    assert missing_rgb == {"0003"}


def test_yolo_box_contract_accepts_valid_and_catches_overflow() -> None:
    assert validate_yolo_box(YoloBox(0, 0.5, 0.5, 0.2, 0.3), num_classes=5) == []
    violations = validate_yolo_box(YoloBox(9, 1.2, 0.5, 0.0, 0.3), num_classes=5)
    assert any("class_id" in v for v in violations)
    assert any("x_center" in v for v in violations)
    assert any("positive" in v for v in violations)
