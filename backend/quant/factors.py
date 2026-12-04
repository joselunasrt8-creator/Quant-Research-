"""Transparent, missing-data-aware factor scoring primitives."""
from __future__ import annotations

import numpy as np
import pandas as pd


def percentile_score(values: pd.Series, higher_is_better: bool = True) -> pd.Series:
    numeric = pd.to_numeric(values, errors="coerce")
    if not higher_is_better:
        numeric = -numeric
    out = pd.Series(np.nan, index=values.index, dtype=float)
    valid = numeric.dropna()
    if not valid.empty:
        out.loc[valid.index] = valid.rank(pct=True, method="average") * 100.0
    return out


def weighted_score(
    frame: pd.DataFrame,
    weights: dict[str, float],
    min_coverage: float = 0.5,
) -> pd.DataFrame:
    """Return score and available-weight coverage; renormalize available factors.

    Coverage is the sum of configured weights for non-null factors. Scores are
    withheld when coverage is below min_coverage rather than hiding data gaps.
    """
    if not weights or any(weight < 0 for weight in weights.values()):
        raise ValueError("Weights must be non-empty and non-negative.")
    total = float(sum(weights.values()))
    if total <= 0:
        raise ValueError("At least one weight must be positive.")

    present_weight = pd.Series(0.0, index=frame.index)
    weighted_sum = pd.Series(0.0, index=frame.index)
    for column, weight in weights.items():
        if column not in frame.columns:
            continue
        values = pd.to_numeric(frame[column], errors="coerce")
        valid = values.notna()
        present_weight.loc[valid] += weight
        weighted_sum.loc[valid] += values.loc[valid] * weight

    coverage = present_weight / total
    score = weighted_sum.div(present_weight.where(present_weight > 0))
    score = score.where(coverage >= min_coverage)
    return pd.DataFrame({"score": score, "coverage": coverage})
