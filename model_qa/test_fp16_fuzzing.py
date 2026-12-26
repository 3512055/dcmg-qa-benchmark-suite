"""Numerical stability fuzzing tests inspired by DCMG-Net FP16 stabilization.

Background:
- Under extreme low-light (< 0.02 normalized luminance) or saturated inputs (255),
  gated fusion layers in FP16 can suffer BatchNorm variance collapse or NaN/Inf.
- These pure-Python reference tests verify the boundary logic (SNR day-switch
  cutoff and variance-floor guard) without requiring a GPU in CI.
"""

from __future__ import annotations

import math

LOW_SNR_THRESHOLD = 0.02
VARIANCE_FLOOR = 0.08


def should_disable_optical_branch(mean_normalized_luminance: float) -> bool:
    """Trigger `I_day_switch = 0` when optical luminance falls below noise floor."""
    if not math.isfinite(mean_normalized_luminance):
        return True
    return mean_normalized_luminance < LOW_SNR_THRESHOLD


def guarded_variance(raw_variance: float, floor: float = VARIANCE_FLOOR) -> float:
    """Enforce minimum variance lower bound to prevent FP16 BN division blow-up."""
    if not math.isfinite(raw_variance) or raw_variance < floor:
        return floor
    return raw_variance


def test_low_light_and_nan_trigger_optical_cutoff() -> None:
    assert should_disable_optical_branch(0.0) is True
    assert should_disable_optical_branch(0.015) is True
    assert should_disable_optical_branch(float("nan")) is True
    assert should_disable_optical_branch(0.02) is False
    assert should_disable_optical_branch(0.65) is False


def test_variance_floor_prevents_bn_collapse() -> None:
    assert guarded_variance(0.0) == VARIANCE_FLOOR
    assert guarded_variance(0.01) == VARIANCE_FLOOR
    assert guarded_variance(float("nan")) == VARIANCE_FLOOR
    assert guarded_variance(float("inf")) == VARIANCE_FLOOR
    assert guarded_variance(0.25) == 0.25
