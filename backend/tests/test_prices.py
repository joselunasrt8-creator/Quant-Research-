import pandas as pd
from quant.prices import calculate_price_features


def test_dollar_volume_uses_close_times_volume():
    dates = pd.date_range("2024-01-01", periods=270, freq="B")
    history = pd.DataFrame({
        "Close": [10.0] * 270,
        "Volume": [1000] * 270,
    }, index=dates)
    features = calculate_price_features(history)
    assert features["avg_dollar_volume_20d"] == 10000.0
