import pandas as pd
from quant.factors import weighted_score


def test_weighted_score_renormalizes_and_reports_coverage():
    frame = pd.DataFrame({"a": [80.0, None], "b": [60.0, 90.0]})
    result = weighted_score(frame, {"a": 0.5, "b": 0.5}, min_coverage=0.5)
    assert result.loc[0, "score"] == 70.0
    assert result.loc[0, "coverage"] == 1.0
    assert result.loc[1, "score"] == 90.0
    assert result.loc[1, "coverage"] == 0.5


def test_weighted_score_hides_insufficient_coverage():
    frame = pd.DataFrame({"a": [None], "b": [90.0]})
    result = weighted_score(frame, {"a": 0.75, "b": 0.25}, min_coverage=0.5)
    assert pd.isna(result.loc[0, "score"])
    assert result.loc[0, "coverage"] == 0.25
